"""Snapshot one frame just after each key voice word, labelled, into ../stills/cues/_sheet.jpg."""
import glob, os, shutil, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vert import REPO  # noqa: E402
sys.path.insert(0, os.path.join(REPO, "rig"))
from PIL import Image, ImageDraw, ImageFont
import shots

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CUES = [("s01", "coffee", .3), ("s02", "goats", .4), ("s03", "wide", .3), ("s03", "awake", .35), ("s04", "drank", .3), ("s05", "schools", .3),
        ("s06", "ban", .3), ("s06", "last", .5), ("s07", "coffee", .3), ("s08", "insuring", .35), ("s09", "hidden", .3), ("s10", "coffee", .4),
        ("s11", "espresso", .5), ("s12", "billion", .4), ("s13", "goat", .5), ("s13", "goat", 1.3)]

L = shots._TL["lines"]
ts = [round(L[sid]["cut"] + shots.at(sid, w) + dt, 2) for sid, w, dt in CUES]
out = os.path.join(ROOT, "stills", "cues")
tmp = os.path.join(out, "_tmp")
shutil.rmtree(out, ignore_errors=True)
subprocess.run(f'npx --yes hyperframes@0.9.72 snapshot --at {",".join(map(str, ts))} --no-end -o "{tmp}"', shell=True, cwd=os.path.join(ROOT, "project"), capture_output=True)
frames = sorted(glob.glob(os.path.join(tmp, "frame-*.png")))
font = ImageFont.truetype("arialbd.ttf", 26)
tw, th, cols = 270, 480, 8
sheet = Image.new("RGB", (tw * cols, (th + 40) * ((len(frames) + cols - 1) // cols)), "#1d1a17")
for i, ((sid, w, dt), t, f) in enumerate(zip(CUES, ts, frames)):
    x, y = (i % cols) * tw, (i // cols) * (th + 40)
    sheet.paste(Image.open(f).convert("RGB").resize((tw, th)), (x, y + 40))
    ImageDraw.Draw(sheet).text((x + 8, y + 6), f'{sid} "{w}" {t:.2f}s', fill="#f2c230", font=font)
sheet.save(os.path.join(out, "_sheet.jpg"), quality=86)
print(len(frames), "frames")
