"""Build the vertical short (1080x1920) as one HyperFrames project, using the chibi rig in rig/.
Shots are drawn in the rig's 1920x1080 world and cropped by a 9:16 viewBox (sh["vb"] = (x0, y0, w)).
usage: python vert.py            -> writes ../project/index.html + compositions
       python vert.py stills     -> also snapshots one frame per shot into ../stills"""
import glob, json, os, re, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
def find_root():
    """Pipeline root (holds rig/, assets/, proj/): $SVP_ROOT, else a parent folder with rig/, else build/.svp_root (written by new_short.py)."""
    if os.environ.get("SVP_ROOT"):
        return os.environ["SVP_ROOT"]
    d = HERE
    while os.path.dirname(d) != d:
        if os.path.isdir(os.path.join(d, "rig")) and os.path.isdir(os.path.join(d, "proj")):
            return d
        d = os.path.dirname(d)
    f = os.path.join(HERE, ".svp_root")
    if os.path.exists(f):
        return open(f, encoding="utf-8").read().strip()
    raise SystemExit("pipeline root not found: set SVP_ROOT")


REPO = find_root()
IL = os.path.join(REPO, "rig")
sys.path.insert(0, IL)
sys.path.insert(0, HERE)
import tpl  # noqa: E402
from lib import scene as _scene, snow_html  # noqa: E402

ROOT = os.path.join(HERE, "..")
PROJ = os.path.join(ROOT, "project")
W, H = 1080, 1920


def verticalize(html, vb):
    x0, y0, w = vb
    h = w * 16 / 9
    html = html.replace('data-width="1920" data-height="1080"', f'data-width="{W}" data-height="{H}"')
    html = html.replace("svg.layer{position:absolute;left:0;top:0;width:1920px;height:1080px;", f"svg.layer{{position:absolute;left:0;top:0;width:{W}px;height:{H}px;")
    html = html.replace('<svg class="layer" viewBox="0 0 1920 1080"', f'<svg class="layer" viewBox="{x0} {y0} {w} {h:.1f}" preserveAspectRatio="xMidYMid slice"')
    return html


def overlay(total):
    dust, djs = snow_html("ov-d", 26, 0, total, 9, color="#fff3d6", big=5)
    dust = re.sub(r"left:([0-9.]+)px", lambda m: f"left:{float(m.group(1)) * W / 1920:.0f}px", dust)
    dust = re.sub(r"top:([0-9.]+)px", lambda m: f"top:{float(m.group(1)) * H / 1080:.0f}px", dust)
    body = (f'<img src="assets/grain.png" style="position:absolute;inset:0;width:{W}px;height:{H}px;object-fit:cover;mix-blend-mode:overlay;opacity:.05"/>'
            f'<div class="full" style="background:radial-gradient(ellipse at 50% 50%,rgba(0,0,0,0) 58%,rgba(20,12,6,.3) 100%)"></div>'
            f'<div id="ov-dust" style="position:absolute;inset:0;opacity:.3">{dust}</div>')
    return verticalize(_scene("overlay", "#root{pointer-events:none;}", body, djs), (0, 0, 1))


def link_assets():
    src = os.path.join(REPO, "assets")
    os.makedirs(os.path.join(PROJ, "assets"), exist_ok=True)
    d = os.path.join(PROJ, "assets", "fonts")
    if not os.path.exists(d):
        shutil.copytree(os.path.join(src, "fonts"), d)
    shutil.copy(os.path.join(src, "grain.png"), os.path.join(PROJ, "assets", "grain.png"))
    for f in ("package.json", "hyperframes.json"):
        shutil.copy(os.path.join(REPO, "proj", f), os.path.join(PROJ, f))


def build():
    import shots
    os.makedirs(os.path.join(PROJ, "compositions"), exist_ok=True)
    link_assets()
    for f in os.listdir(os.path.join(PROJ, "compositions")):
        os.remove(os.path.join(PROJ, "compositions", f))
    # snap every cut to a whole frame; each clip runs exactly to the next one (no sub-frame gaps showing the background)
    cum, edges = 0.0, [0.0]
    for d, _ in shots.SHOTS:
        cum += d
        edges.append(round(round(cum * 30) / 30, 4))  # rounded once, durations below are exact differences of these
    hosts = []
    for k, (_, fn) in enumerate(shots.SHOTS):
        t, dur = edges[k], round(edges[k + 1] - edges[k], 4)
        sh = fn(dur)
        sh["dur"] = dur
        sid = sh["id"]
        spk = shots.SPEAKER.get(sid)
        for p in sh.get("people", []):  # only the speaker's mouth moves, and it follows the voice
            p["anim"] = tuple(a for a in p["anim"] if a[0] != "talk")
            if p["pid"] == spk:
                p["kw"]["mouth"] = "talk"
        if spk:
            sh["js"] = sh.get("js", "") + shots.lip_js(sid, spk, dur)
        html = verticalize(tpl.build_shot(sh), sh.get("vb", (580, -200, 760)))
        open(os.path.join(PROJ, "compositions", f"{sid}.html"), "w", encoding="utf-8").write(html)
        hosts.append(f'<div id="{sid}" class="clip" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html" data-start="{t:.4f}" data-duration="{dur:.4f}" '
                     f'data-track-index="1" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:1"></div>')
    t = round(edges[-1], 4)
    open(os.path.join(PROJ, "compositions", "overlay.html"), "w", encoding="utf-8").write(overlay(t))
    hosts.append(f'<div id="overlay" class="clip" data-composition-id="overlay" data-composition-src="compositions/overlay.html" data-start="0" data-duration="{t}" '
                 f'data-track-index="2" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:5"></div>')
    html = f"""<!doctype html>
<html lang="en"><head><meta charset="UTF-8" /><meta name="viewport" content="width={W}, height={H}" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>*{{margin:0;padding:0;box-sizing:border-box;}}html,body{{margin:0;width:{W}px;height:{H}px;overflow:hidden;background:#1d1a17;}}#root{{position:relative;width:100%;height:100%;}}</style>
</head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{t}" data-width="{W}" data-height="{H}">
{chr(10).join(hosts)}
</div>
<script>const tl = gsap.timeline({{ paused: true }}); window.__timelines["main"] = tl;</script>
</body></html>
"""
    open(os.path.join(PROJ, "index.html"), "w", encoding="utf-8").write(html)
    print(f"{len(shots.SHOTS)} shots, {t}s")
    return t


def stills(only=None):
    html = open(os.path.join(PROJ, "index.html"), encoding="utf-8").read()
    clips = [(m.group(1), float(m.group(2)), float(m.group(3))) for m in
             re.finditer(r'<div id="([a-z0-9]+)" class="clip"[^>]*data-start="([0-9.]+)" data-duration="([0-9.]+)"', html) if m.group(1) != "overlay"]
    if only:
        clips = [c for c in clips if c[0] in only]
    ts = [round(s + max(0.2, min(d * 0.8, d - 0.3)), 2) for _, s, d in clips]
    tmp = os.path.join(ROOT, "stills", "_tmp")
    shutil.rmtree(tmp, ignore_errors=True)
    subprocess.run(f'npx --yes hyperframes@0.9.72 snapshot --at {",".join(map(str, ts))} --no-end -o "{tmp}"', shell=True, cwd=PROJ, capture_output=True)
    for (sid, _, _), f in zip(clips, sorted(glob.glob(os.path.join(tmp, "frame-*.png")))):
        shutil.copy(f, os.path.join(ROOT, "stills", f"{sid}.png"))
    print("stills:", len(clips))


def mux(video, out):
    """Voice first: vo/voice.wav (built by voice.py align) already sits on the shot timeline. Loudnorm to -14 LUFS, mux onto the silent render."""
    args = ["ffmpeg", "-y", "-loglevel", "error", "-i", video, "-i", os.path.join(ROOT, "vo", "voice.wav")]
    fc = "[1:a]acompressor=threshold=-20dB:ratio=3:attack=5:release=80:makeup=2,loudnorm=I=-14:TP=-1.5:LRA=11{measured},aresample=48000[a]"
    probe = subprocess.run([a if a != "error" else "info" for a in args] + ["-filter_complex", fc.replace("{measured}", ":print_format=json"), "-map", "[a]", "-f", "null", "-"],
                           capture_output=True, text=True).stderr
    m = json.loads(probe[probe.rindex("{"):probe.rindex("}") + 1])
    fc = fc.replace("{measured}", f":measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
                    f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    args += ["-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out]
    subprocess.run(args, check=True)
    print("muxed", out)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "mux":
        mux(os.path.join(ROOT, "out", "coffee-short.mp4"), os.path.join(ROOT, "out", "coffee-short-vo.mp4"))
        sys.exit()
    build()
    if len(sys.argv) > 1 and sys.argv[1] == "stills":
        os.makedirs(os.path.join(ROOT, "stills"), exist_ok=True)
        stills(sys.argv[2].split(",") if len(sys.argv) > 2 else None)
