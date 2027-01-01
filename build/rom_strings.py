import re
from pathlib import Path

rom = Path("build/feather.gba").read_bytes()
strings = re.findall(rb"[ -~]{6,}", rom)
want = [b"FEATHER", b"BIRD", b"MAPS", b"CROW", b"NOTES", b"KEEPSAKE", b"SEAWATCH"]
for w in want:
    hits = [s for s in strings if w in s][:4]
    print(w.decode(), "->", [h.decode(errors="replace")[:60] for h in hits])
print("count", len(strings))
for s in strings[:25]:
    print(" ", s.decode(errors="replace")[:70])
