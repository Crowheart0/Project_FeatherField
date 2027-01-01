"""Round AC: restore the pinned visits table, drop the duplicate 18s.

Only slot 6 changes (18 -> 3/6), and both are the same (cost 1, time 1)
class as CRESTED MYNA, so every cost/time assertion stays valid.
"""
from pathlib import Path
import re

rows = [
    ("Nanhui (Shanghai)", [ 0, 1, 2, 3, 4, 5, 6, 7, 8]),
    ("Zhejiang",          [ 9,22,14,18,10,20, 3, 7,11]),
    ("Jiangsu",           [12,22,23,18,13,24, 6, 7,17]),
    ("Fujian",            [15,22,25,18,16,27, 3, 7,26]),
    ("Jiangxi",           [21,22,28,18,19,29, 6, 7,11]),
    ("Hunan",             [ 9,22,14,18,10,20, 3, 7,17]),
    ("Sichuan",           [12,15,23,18,13,24, 6, 7,26]),
    ("Yunnan",            [21, 9,25,18,16,27, 3, 7,26]),
    ("Guizhou",           [12,22,28,18,19,29, 6, 7,11]),
    ("Heilongjiang",      [15,22,23,18,10,24, 6, 7,17]),
    ("Jilin",             [21,22,25,18,13,27, 3, 7,26]),
    ("Liaoning",          [ 9,22,28,18,16,29, 6, 7,11]),
    ("The pelagic run",   [37,31,30,35,32,33,38,34,36]),
]

for name, ids in rows:
    assert len(ids) == 9, name
    assert len(set(ids)) == 9, (name, ids)

lines = ["        {%s}, /* %s */" % (",".join("%2d" % i for i in ids), name)
         for name, ids in rows]
new = ("    static const uint8_t visits[REGION_COUNT+1][9] = {\n"
       + "\n".join(lines) + "\n    };")

sp = Path("src/game/species_data.h")
text = sp.read_text(encoding="utf-8")
text2 = re.sub(r"    static const uint8_t visits\[REGION_COUNT\+1\]\[9\] = \{.*?\n    \};",
               new, text, flags=re.S)
assert text2 != text
sp.write_text(text2, encoding="utf-8")
print("visits restored + de-duplicated")
