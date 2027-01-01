import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
src = ""
for f in list((ROOT / "scripts").glob("*.py")) + list((ROOT / "tests").glob("*.py")):
    src += f.read_text(encoding="utf-8", errors="replace")
ids = set(re.findall(r'''["']([A-Z][A-Z0-9]+-[0-9]{2})["']''', src))
cat = set()
for f in ("tests/case_catalog.json", "tests/storage_cases.json", "tests/game_extensions.json"):
    cat |= set(json.load(open(ROOT / f, encoding="utf-8")))
print("script emitted", len(ids))
print("unmatched catalog:", sorted(cat - ids))
print("extra script:", sorted(ids - cat))
