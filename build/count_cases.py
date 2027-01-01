import sys
from pathlib import Path

sys.path.insert(0, str(Path("scripts").resolve()))
import test as t  # noqa: E402

ids = list(t.CORE) + list(t.HARDWARE)
print("core", len(t.CORE), "hardware", len(t.HARDWARE), "total", len(ids))
print("unique", len(set(ids)))
print("ids", ",".join(ids))
