"""Contact sheet of stills/*.png (vertical frames), labelled."""
import glob, os, sys
from PIL import Image, ImageDraw, ImageFont
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
F = ImageFont.truetype(os.path.join(R, "project", "assets", "fonts", "Baloo2.ttf"), 30)
fs = sorted(glob.glob(os.path.join(R, "stills", "s*.png")))
W, H, C = 360, 640, 7
rows = (len(fs) + C - 1) // C
sh = Image.new("RGB", (C * W, rows * (H + 40)), "#222")
d = ImageDraw.Draw(sh)
for i, f in enumerate(fs):
    x, y = (i % C) * W, (i // C) * (H + 40)
    sh.paste(Image.open(f).convert("RGB").resize((W - 6, H)), (x + 3, y + 40))
    d.text((x + 8, y + 2), os.path.basename(f)[:-4], fill="#fff", font=F)
sh.save(os.path.join(R, "stills", sys.argv[1] if len(sys.argv) > 1 else "_sheet.jpg"), quality=86)
