"""Start a new short from the tea template.
usage: python new_short.py <dest folder>
Copies shorts/tea/build into <dest>/build and points it at this pipeline (build/.svp_root)."""
import os, shutil, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

if len(sys.argv) != 2:
    sys.exit(__doc__)
dest = os.path.abspath(sys.argv[1])
if os.path.exists(os.path.join(dest, "build")):
    sys.exit(f"{dest}/build already exists")
shutil.copytree(os.path.join(ROOT, "shorts", "tea", "build"), os.path.join(dest, "build"), ignore=shutil.ignore_patterns("__pycache__"))
for d in ("vo", "out", "stills"):
    os.makedirs(os.path.join(dest, d), exist_ok=True)
open(os.path.join(dest, "build", ".svp_root"), "w", encoding="utf-8").write(ROOT)
print("new short:", dest)
print("next: edit build/voice.py LINES, then run  python voice.py take  and  python voice.py align  in build/")
