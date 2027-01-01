import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
text = (ROOT / 'src/game/species_data.h').read_text(encoding='utf-8')
birds = re.findall(r'\{"([^"]*)",\s*"[^"]*",\s*"[^"]*",\s*(\d+),\s*(\d+),\s*(\d+)\}', text)
print(len(birds))
for i, (n, c, r, t) in enumerate(birds):
    print(i, n, c, r, t)
block = re.search(r'static const uint8_t visits\[REGION_COUNT\+1\]\[9\] = \{(.*?)\};', text, re.S).group(1)
rows = [[int(v) for v in re.findall(r'\d+', line)] for line in block.splitlines() if '{' in line]
for r, row in enumerate(rows):
    bad = []
    for h in range(3):
        group = row[h*3:h*3+3]
        costs = sorted(int(birds[i][1]) for i in group)
        if costs != [1, 2, 3]:
            bad.append((h, group, costs))
    print(r, row, 'BAD', bad if bad else '')
