import hashlib
import zipfile
from pathlib import Path

p = Path("dist/feather-field-playtest-524030910003.zip")
with zipfile.ZipFile(p) as z:
    print("entries", z.namelist())
    rom = z.read("feather.gba")
    print("rom bytes", len(rom), "sha", hashlib.sha256(rom).hexdigest()[:24])
    head = rom[:32]
    print("gba header ascii", head[4:16])
    print("entry point", hex(int.from_bytes(head[0:4], "little")))
    txt = z.read("PLAYTEST.txt").decode("utf-8")
    print("readme lines", len(txt.splitlines()), "mentions TEST MODE:", "TEST MODE" in txt)
