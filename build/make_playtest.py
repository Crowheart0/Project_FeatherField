"""Build a small playtest zip for a friend: ROM + readme + demo + checksums."""
import hashlib
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "dist" / "feather-field-playtest-524030910003.zip"
ROM = ROOT / "build" / "feather.gba"
DEMO = ROOT / "demo.mp4"
README_SRC = ROOT / "build" / "playtest-readme.txt"

assert ROM.is_file(), "build the ROM first"
readme = README_SRC.read_text(encoding="utf-8")
# keep the printed instructions inside the package as PLAYTEST.txt
files = [(ROM, "feather.gba")]
if DEMO.is_file():
    files.append((DEMO, "demo.mp4"))

lines = [readme.rstrip() + "\n\nSHA256\n------\n"]
for path, name in files:
    lines.append(f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {name}\n")

OUT.parent.mkdir(exist_ok=True)
with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    z.writestr("PLAYTEST.txt", "".join(lines))
    for path, name in files:
        z.write(path, name)
print("wrote", OUT, OUT.stat().st_size, "bytes")
for path, name in files:
    print(name, path.stat().st_size, hashlib.sha256(path.read_bytes()).hexdigest()[:16])
