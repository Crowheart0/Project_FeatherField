"""Round AC: real-province visits table, nine distinct birds per station."""
from pathlib import Path
import re

sp = Path("src/game/species_data.h")
text = sp.read_text(encoding="utf-8")

land = [
    ("Nanhui (Shanghai)",   [0, 1, 2, 3, 4, 5, 6, 7, 8]),
    ("Zhejiang",            [12,13,11, 9,10,17, 15,16,23]),
    ("Jiangsu",             [15,13,29, 0,19,20, 6,10,27]),
    ("Fujian",              [12,16,23, 18, 1,11, 21,19,17]),
    ("Jiangxi",             [ 9, 7,14, 15, 1,23, 12,10,17]),
    ("Hunan",               [18, 7,11, 21,10,14, 12,16,24]),
    ("Sichuan",             [12, 1,26,  9,10,23, 15, 4,24]),
    ("Yunnan",              [21, 1,17, 12,16,24, 15, 4,23]),
    ("Guizhou",             [12, 4,24, 15,13,26,  9,10,23]),
    ("Heilongjiang",        [ 0,22,25,  6, 4,27,  3,10,28]),
    ("Jilin",               [15, 7,20, 12,10,26,  9, 4,28]),
    ("Liaoning",            [ 6,10,27,  0,13, 8, 12,16,25]),
]
pelagic = ("The pelagic run", [37,31,30, 35,32,33, 38,34,36])

cost = {0:1,3:1,6:1,9:1,12:1,15:1,18:1,21:1,
        1:2,4:2,7:2,10:2,13:2,16:2,19:2,22:2,
        2:3,5:3,8:3,11:3,14:3,17:3,20:3,23:3,24:3,25:3,26:3,27:3,28:3,29:3}

for name, ids in land:
    assert len(ids) == 9, name
    assert len(set(ids)) == 9, name
    for h in range(3):
        triple = ids[h*3:h*3+3]
        got = [cost[i] for i in triple]
        assert got == [1, 2, 3], (name, h, got)

lines = []
for name, ids in land + [pelagic]:
    lines.append("        {%s}, /* %s */" % (",".join("%2d" % i for i in ids), name))
new = ("    static const uint8_t visits[REGION_COUNT+1][9] = {\n"
       + "\n".join(lines) + "\n    };")
text2 = re.sub(r"    static const uint8_t visits\[REGION_COUNT\+1\]\[9\] = \{.*?\n    \};",
               new, text, flags=re.S)
assert text2 != text
sp.write_text(text2, encoding="utf-8")
print("visits rewritten:", len(lines), "rows")
