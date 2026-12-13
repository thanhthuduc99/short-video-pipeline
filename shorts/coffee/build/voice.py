"""Voice first. Whisper word-times the read and the shots are cut at the pauses between lines.
Vivibe puts a stray sound ("stare", "street"...) at the start of every generation, and splits long text into chunks
(each with its own stray sound). So the script is read in short groups of 2-3 sentences, each opened with a throwaway
word that soaks up the stray sound and is cut off; every group is checked against the script and re-read if it fails.
Key: VIVIBE_API_KEY env var or a .env in a parent folder (never printed).
usage: python voice.py take    -> ../vo/g<N>.wav per group (raw reads cached in g<N>_<try>.raw.wav), joined ../vo/take.wav
       python voice.py align   -> ../vo/voice.wav, timeline.json (cuts + word times), mouth.json (lip sync), script.txt
       python voice.py check   -> list problems in voice.wav against the script
       python voice.py mouth   -> redo mouth.json only"""
import difflib, json, os, re, shutil, subprocess, sys, time, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
VO = os.path.join(HERE, "..", "vo")
VOICE = "dEjExwsAqLQdBvWshgV955"
SPEED = 1.05
API = "https://api.lucylab.io/json-rpc"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130 Safari/537.36"
LEAD, HOLD, FPS = 0.3, 1.5, 30  # silence before the read, hold after the last word, lip-sync rate

LINES = {
    "s01": "The entire history of coffee, in forty-five seconds.",
    "s02": "In Ethiopia, a goat herder saw his goats would not sleep.",
    "s03": "So he tried the berries, and he was wide awake.",
    "s04": "By the fourteen hundreds, Sufi monks in Yemen drank it to pray all night.",
    "s05": "Istanbul opened the first coffeehouses, called schools of the wise.",
    "s06": "Mecca tried to ban it. The ban didn't last.",
    "s07": "In London, they were penny universities: coffee, news and debate for a penny.",
    "s08": "At Lloyd's coffee house, merchants started insuring ships.",
    "s09": "Then, legend says, seeds reached Brazil hidden in a bouquet.",
    "s10": "Today, Brazil grows one in three coffee beans on Earth.",
    "s11": "And in eighteen eighty-four, Turin built the first espresso machine.",
    "s12": "Now we drink over two billion cups a day.",
    "s13": "So next time you sip one, thank a goat.",
}


def key():
    """VIVIBE_API_KEY from the environment, else from the nearest .env in this folder's parents (never printed)."""
    if os.environ.get("VIVIBE_API_KEY"):
        return os.environ["VIVIBE_API_KEY"]
    d = HERE
    while os.path.dirname(d) != d:
        env = os.path.join(d, ".env")
        m = re.search(r"^VIVIBE_API_KEY=(.+)$", open(env, encoding="utf-8").read(), re.M) if os.path.isfile(env) else None
        if m:
            return m.group(1).strip().strip('"')
        d = os.path.dirname(d)
    raise SystemExit("set VIVIBE_API_KEY (env var or a .env file in a parent folder)")


def rpc(method, inp):
    req = urllib.request.Request(API, json.dumps({"method": method, "input": inp}).encode(),
                                 {"Authorization": f"Bearer {key()}", "Content-Type": "application/json", "User-Agent": UA})
    for i in range(5):
        try:
            data = json.load(urllib.request.urlopen(req, timeout=60))
            break
        except OSError:
            if i == 4:
                raise
            time.sleep(5)
    if data.get("error"):
        raise RuntimeError(f"{method}: {str(data['error'].get('message', ''))[:200]}")
    return data["result"]


def tts(text):
    for i in range(30):
        try:
            sub = rpc("ttsLongText", {"text": text, "userVoiceId": VOICE, "speed": SPEED})
            break
        except RuntimeError as e:
            if not re.search(r"export in progress|Invalid projectExportId", str(e), re.I) or i == 29:
                raise
            time.sleep(8)
    for _ in range(200):
        st = rpc("getExportStatus", {"projectExportId": sub["projectExportId"]})
        if st["state"] == "completed":
            return urllib.request.urlopen(urllib.request.Request(st["url"], headers={"User-Agent": UA}), timeout=120).read()
        if st["state"] in ("failed", "error"):
            raise RuntimeError("export failed")
        time.sleep(3)
    raise RuntimeError("export timeout")


def norm(w):
    return re.sub(r"[^a-z0-9]", "", w.lower())


def envelope(f):
    """dB per 10 ms frame (16 kHz mono)."""
    import numpy as np
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", f, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
    x = np.frombuffer(raw, np.int16).astype(float) / 32768
    n = len(x) // 160
    return 20 * np.log10(np.sqrt((x[:n * 160].reshape(n, 160) ** 2).mean(1)) + 1e-9)


_MODEL = None


def transcribe(f, e):
    """Whisper word times; a word right after a pause is snapped to where the sound comes back (Whisper puts it early)."""
    global _MODEL
    if _MODEL is None:
        from faster_whisper import WhisperModel
        _MODEL = WhisperModel("large-v3", device="cpu", compute_type="int8")
    segs, _ = _MODEL.transcribe(f, word_timestamps=True, language="en")
    words = [[w.word.strip(), round(w.start, 3), round(w.end, 3)] for s in segs for w in s.words]
    n = len(e)
    for w in words:
        a, b = int(w[1] * 100), min(n, int(w[1] * 100) + 40)
        quiet = [i for i in range(a, b) if e[i] < -55]
        if quiet and quiet[-1] + 1 < min(n, int(w[2] * 100)):
            w[1] = round((quiet[-1] + 1) / 100, 3)
    return words


def line_starts(words):
    """Index of each line's first word in the Whisper words: match the line's first two tokens (or tokens 2-3), in order."""
    idx, j0 = [], 0
    ws = [norm(w[0]) for w in words]
    for sid, text in LINES.items():
        t = [norm(x) for x in text.split()]
        for j in range(j0, len(ws) - 1):
            if (ws[j], ws[j + 1]) == (t[0], t[1]):
                break
            if (ws[j], ws[j + 1]) == (t[1], t[2]):  # first word missed by Whisper (or merged): line starts here
                j = j - 1 if j > j0 and ws[j - 1] == t[0] else j
                break
        else:
            raise SystemExit(f"{sid}: cannot find '{' '.join(t[:3])}' in the take")
        idx.append(j)
        j0 = j + 1
    return idx


GROUPS = [("s01", "s02"), ("s03", "s04"), ("s05", "s06"), ("s07", "s08"), ("s09", "s10"), ("s11", "s12", "s13")]
LEADINS = ("Okay.", "Alright.", "Right then.", "Well.")  # same text = same cached read, so each retry changes the throwaway word
NUM = {"45": "fortyfive", "1400s": "fourteenhundreds", "1884": "eighteeneightyfour", "2": "two", "1": "one", "3": "three"}
SR = 48000


def pcm(f):
    import numpy as np
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32)


def write_pcm(x, f):
    import numpy as np
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-", f],
                   input=np.clip(x, -32768, 32767).astype(np.int16).tobytes(), check=True)


def dead_gaps(e, min_s=0.3):
    out, run = [], 0
    for i, v in enumerate(list(e) + [0]):
        if v < -100:
            run += 1
        else:
            if run >= min_s * 100 and i - run > 0 and i < len(e):
                out.append(((i - run) / 100, i / 100))
            run = 0
    return out


def letters(tokens):
    return "".join(NUM.get(norm(t), norm(t)) for t in tokens)


def check(f, text):
    """Problems in a clip: dead air, words heard that are not in the text (or missing), stretched words, sound before the first word."""
    e = envelope(f)
    words = transcribe(f, e)
    hard, soft = [], []
    for a, b in dead_gaps(e):
        hard.append(f"dead air {a:.2f}-{b:.2f}")
    exp, got = letters(text.split()), letters([w[0] for w in words])
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, exp, got, autojunk=False).get_opcodes():
        if op != "equal" and max(i2 - i1, j2 - j1) >= 3:
            hard.append(f"{op}: script '{exp[i1:i2]}' / heard '{got[j1:j2]}'")
    for w, s, x in words:
        n = len(letters([w]))
        if x - s > 0.15 + 0.08 * n:
            soft.append(f"long '{w}' {x - s:.2f}s at {s:.2f}")
    if words:
        pre = [i for i in range(0, max(0, int(words[0][1] * 100) - 3)) if e[i] > -40]
        if pre:
            hard.append(f"sound before first word at {pre[0] / 100:.2f}s")
    return hard, soft


def read_group(gi, attempt):
    """One Vivibe read of a group, opened with a throwaway word; returns the clean clip path (lead-in cut) or None."""
    grp = GROUPS[gi]
    text = " ".join(LINES[s] for s in grp)
    raw = os.path.join(VO, f"g{gi}_{attempt}.raw.wav")
    if not os.path.exists(raw):
        data = tts(f"{LEADINS[attempt]} {text}")
        open(raw, "wb").write(data)
    x = pcm(raw)
    tmp = os.path.join(VO, "_tmp.wav")
    write_pcm(x, tmp)
    e = envelope(tmp)
    words = transcribe(tmp, e)
    ws = [norm(w[0]) for w in words]
    t = [norm(v) for v in LINES[grp[0]].split()]
    j = next((k for k in range(len(ws) - 1) if (ws[k], ws[k + 1]) == (t[0], t[1])), None)
    if j is None:
        j = next((k for k in range(len(ws) - 1) if (ws[k], ws[k + 1]) == (t[1], t[2])), None)
    if not j:  # None, or 0 = the lead-in was not heard as a separate word
        return None, [f"line start not found after the lead-in: {' '.join(w[0] for w in words[:5])}"]
    q = [i for i in range(int(words[j - 1][2] * 100), int(words[j][1] * 100) + 1) if e[i] < -50]
    if not q:
        return None, ["no pause between the lead-in and the line"]
    a = max(0, int((q[-1] / 100 - 0.03) * SR))
    loud = [i for i in range(len(e)) if e[i] > -50]
    b = min(len(x), int((loud[-1] / 100 + 0.12) * SR))
    clip = x[a:b].copy()
    f = int(0.01 * SR)
    clip[:f] *= [i / f for i in range(f)]
    clip[-f:] *= [1 - i / f for i in range(f)]
    out = os.path.join(VO, f"g{gi}.wav")
    write_pcm(clip, out)
    hard, soft = check(out, text)
    return (None if hard else out), hard + [s + " (check)" for s in soft]


def make_take():
    """Read every group (re-reading failures), then join them with sentence-length pauses into take.wav."""
    import numpy as np
    parts = []
    for gi in range(len(GROUPS)):
        for attempt in range(len(LEADINS)):
            out, notes = read_group(gi, attempt)
            print(f"group {gi + 1} try {attempt + 1}: {'OK' if out else 'FAIL'}", *notes, sep="\n   ", flush=True)
            if out:
                break
        else:
            raise SystemExit(f"group {gi + 1}: no clean read after {len(LEADINS)} tries")
        parts += [pcm(out), np.random.default_rng(gi).normal(0, 4, int(0.3 * SR)).astype(np.float32)]  # 0.3 s pause of faint room tone (~-78 dB), not dead air
    write_pcm(np.concatenate(parts[:-1]), os.path.join(VO, "take.wav"))


def mouth(e, total):
    """Lip sync: mouth openness 0..1 per video frame. Speech here runs about -39..-19 dB (10th..90th pct):
    open at -19 dB, shut at -36 dB, so the mouth closes between syllables."""
    op = []
    for f in range(int(total * FPS)):
        i = int(f * 100 / FPS)
        db = max(e[i:i + 3]) if i < len(e) else -90
        op.append(min(1.0, max(0.0, (db + 36) / 17)))
    op = [round(0.25 * op[max(0, i - 1)] + 0.5 * v + 0.25 * op[min(len(op) - 1, i + 1)], 2) for i, v in enumerate(op)]  # light smoothing, no frame-to-frame flicker
    json.dump(dict(fps=FPS, open=op), open(os.path.join(VO, "mouth.json"), "w"))


def align():
    voice = os.path.join(VO, "voice.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(VO, "take.wav"), "-af", f"adelay={int(LEAD * 1000)}|{int(LEAD * 1000)},apad=pad_dur={HOLD}",
                    "-ac", "1", "-ar", "48000", voice], check=True)
    e = envelope(voice)
    words = transcribe(voice, e)
    starts = line_starts(words)
    total = round(len(e) / 100, 3)
    lines, sids = {}, list(LINES)
    for k, sid in enumerate(sids):
        a = starts[k]
        b = starts[k + 1] if k + 1 < len(sids) else len(words)
        ws = words[a:b]
        if k == 0:
            cut = 0.0
        else:  # cut in the middle of the pause before the line (fallback: 0.08 s before its first word)
            prev_end, s0 = words[a - 1][2], ws[0][1]
            q = [i for i in range(int(prev_end * 100), int(s0 * 100) + 1) if i < len(e) and e[i] < -50]
            cut = round((q[0] + q[-1]) / 200, 3) if q else round(s0 - 0.08, 3)
        lines[sid] = dict(start=ws[0][1], cut=cut, text=LINES[sid], words=[[w, round(s - ws[0][1], 3), round(x - ws[0][1], 3)] for w, s, x in ws])
    for k, sid in enumerate(sids):
        nxt = lines[sids[k + 1]]["cut"] if k + 1 < len(sids) else total
        lines[sid]["shot_dur"] = round(nxt - lines[sid]["cut"], 3)
    json.dump(dict(total=total, lines=lines), open(os.path.join(VO, "timeline.json"), "w"), indent=1)

    mouth(e, total)

    with open(os.path.join(VO, "script.txt"), "w", encoding="utf-8") as o:
        for sid in sids:
            L = lines[sid]
            o.write(f"[{L['cut']:05.2f}] {sid}  {L['text']}\n")
            o.write("        " + "  ".join(f"{w}@{L['start'] + s:.2f}" for w, s, _ in L["words"]) + "\n")
        o.write(f"[{total:05.2f}] end\n")
    print(open(os.path.join(VO, "script.txt"), encoding="utf-8").read())


if __name__ == "__main__":
    os.makedirs(VO, exist_ok=True)
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "take":
        make_take()
    elif cmd == "align":
        align()
    elif cmd == "check":
        hard, soft = check(os.path.join(VO, "voice.wav"), " ".join(LINES.values()))
        print("problems:", *(hard or ["none"]), sep="\n   ")
        print("to listen to:", *(soft or ["none"]), sep="\n   ")
    elif cmd == "mouth":
        e = envelope(os.path.join(VO, "voice.wav"))
        mouth(e, json.load(open(os.path.join(VO, "timeline.json")))["total"])
    else:
        print(__doc__)
