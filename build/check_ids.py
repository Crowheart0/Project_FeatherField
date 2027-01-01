import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import test as t  # noqa: E402

src = ""
for pattern in ("*.c", "*.h"):
    for f in (ROOT / "tests").rglob(pattern):
        src += f.read_text(encoding="utf-8", errors="replace")
ids = set(re.findall(r'"([A-Z][A-Z0-9]+-[0-9]{2})"', src))
core = set(t.CORE)
print("emitted ids", len(ids), "core", len(core))
print("missing in sources:", sorted(core - ids))
print("extra in sources:", sorted(ids - core))
print("CORE list:", sorted(core))
