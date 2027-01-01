from pathlib import Path
import re

p = Path("tests/core_test.c")
t = p.read_text(encoding="utf-8")
t = t.replace('#include "rules.h"', '#include "../game/rules.h"', 1)
p.write_text(t, encoding="utf-8")

s = Path("scripts/test.py").read_text(encoding="utf-8")
core = re.search(r"^CORE=\[(.*?)\]", s, re.S).group(1)
ids = [x.strip().strip("'") for x in core.replace("\n", "").split(",")]
print("core count", len(ids))
print("has SAVE-05", "SAVE-05" in ids, "SAVE-06", "SAVE-06" in ids, "BUS-04", "BUS-04" in ids)
hard = re.search(r"^HARDWARE=\[(.*?)\]", s, re.S).group(1)
hids = [x.strip().strip("'") for x in hard.replace("\n", "").split(",")]
print("hardware count", len(hids), "BOOT-01", "BOOT-01" in hids)
