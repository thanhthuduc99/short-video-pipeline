---
name: short-video-pipeline
description: Make a vertical "The Entire History of X" short (1080x1920, 10-60 s) in the chibi cartoon style - flat 2D characters, painted backgrounds, paper-scrap captions, lip sync to an AI voice - rendered with HyperFrames. Use when asked to make a history short in this style, or to add a new short under shorts/.
---

# Short video pipeline

Every short is code. One Python file per short (`shorts/<name>/build/shots.py`) draws each shot as SVG and times every caption and motion to the words of the voiceover.

Examples: `shorts/coffee` (45 s, 13 shots) and `shorts/tea` (11 s, 3 shots, the smallest working short).

## Needs

- Python 3.10+ with `numpy`, `Pillow`, `faster-whisper`
- Node 18+ (`npx hyperframes@0.9.72`), ffmpeg on PATH
- `VIVIBE_API_KEY` as an environment variable, or in `.env` at the repo root (copy `.env.example`). Never commit `.env`.

## Steps for a new short

1. Copy `shorts/tea` to `shorts/<name>`.
2. Script: in `build/voice.py`, set `LINES` (one line = one shot, `s01`, `s02`...), `GROUPS` (2-3 lines per Vivibe read) and `NUM` (how digits in the script are spelled out, e.g. `"10": "ten"`). Change `VOICE` for another voice.
3. Voice:
   - `python voice.py take`: reads each group, cuts the throwaway lead-in word, checks the read against the script with Whisper and re-reads failures. Output `vo/take.wav`.
   - `python voice.py align`: writes `vo/voice.wav`, `vo/timeline.json` (shot cuts and word times), `vo/mouth.json` (lip sync) and `vo/script.txt`.
4. Shots: in `build/shots.py`, write one function per line (`def s01(d)`) and list them in `SHOTS`.
   - Time everything with `at(sid, "word")` and `end_of(sid, "word")`. Never use fixed seconds.
   - `SPEAKER` sets whose mouth follows the voice in each shot.
5. Build and check: `python vert.py stills` writes `project/` and one still per shot in `stills/`. Look at every still before rendering.
6. Render: in `project/`, run `npx --yes hyperframes@0.9.72 render -o ../out/<name>.mp4`.
7. Mux the voice: run `python vert.py mux` in `build/`. It loudness-normalizes the voice to -14 LUFS and writes `out/<name>-vo.mp4`.

## Style rules

- **Crop.** Shots are drawn in a 1920x1080 world and cropped to 9:16 by `vb=(x0, y0, w)`. The default is `(580, -200, 760)`. Keep the characters and props between world x 580 and 1340.
- **Text slots** (vertical px). Keep the top and bottom of the frame clear for the platform UI.

  | Slot | Position |
  |---|---|
  | `tag` (place · year) | top 250 |
  | `plate` / `big` headline | 330-560 |
  | `note` (paper scrap) | about 580 |
  | `sub` | 1640 |

- **Captions.** Captions are short paper scraps and plates. No rubber stamps, and no full-sentence subtitles.
- **Motion in every shot.** Every shot gets at least one move: a camera `push`, steam, a hop, a pop-in, or a prop that falls or slides on a voice word.
- **Grades.** Use one grade per shot: `paper`, `day`, `warm` or `night`. Match the sky helper to it: `DAY`, `WARM` or `NIGHT`.

## Rig map (`rig/`)

| Module | What it holds |
|---|---|
| `tpl.py` | `T()` text kinds (tag, plate, big, stamp, sub, type) and `P()` people; builds a shot into HTML |
| `chibi.py` | Character drawing. Main options: `coat`, `skin` a-d, `hair_style`, `hw` (headwear), `beard_style`, `robe`, `mood`, `mouth` |
| `sets.py` | Scene helpers: `sky`, `landscape`, `street`, `room`, `compose`, `put` (place a person in perspective) |
| `art.py` | Props: cups, steam, shrub, goat, table and more |
| `comp.py`, `comp_r4c.py` | Paper backgrounds, extra headwear |
| `lib.py` | GSAP helpers used in shot JS (`popSvg`, `countFT`, `shake`) |
