import re
from pathlib import Path

base = Path("build/zipbaseline/524030910003_王练文_Project/src/game/species_data.h").read_text(encoding="utf-8")
cur = Path("src/game/species_data.h").read_text(encoding="utf-8")

num = re.compile(r'\{\s*"([^"]+)",\s*"[^"]+",\s*"[^"]*",\s*(\d+),\s*(\d+),\s*(\d+)\s*\}')
cost, time, names = {}, {}, {}
for idx, m in enumerate(num.finditer(cur)):
    cost[idx] = int(m.group(2))
    time[idx] = int(m.group(4))
    names[idx] = m.group(1)
assert len(cost) == 39, len(cost)


def rows(text):
    body = re.search(r"visits\[[^\]]*\]\[9\]\s*=\s*\{(.*?)\n\s*\};", text, re.S).group(1)
    out = []
    for line in body.splitlines():
        nums = re.findall(r"\d+", line)
        if len(nums) == 9:
            out.append([int(n) for n in nums])
    return out


base_rows = rows(base)
assert len(base_rows) == 12, len(base_rows)
cur_rows = rows(cur)
assert len(cur_rows) == 13, len(cur_rows)
pelagic = cur_rows[12]

common = set(range(9))
use = {}
new_rows = [base_rows[0]]
for r in range(1, 12):
    row = []
    for slot, sid in enumerate(base_rows[r]):
        cands = [i for i in range(30) if cost[i] == cost[sid] and time[i] == time[sid]]

        def rank(i):
            scenic = 0
            if r >= 6 and i in (23, 24, 25, 26, 27, 28, 29):
                scenic = 0
            elif r >= 9 and i in (26, 27, 28, 29):
                scenic = 0
            else:
                scenic = 1
            return (1 if i in common else 0, row.count(i), use.get(i, 0), scenic, i)

        cands.sort(key=rank)
        pick = cands[0]
        row.append(pick)
        use[pick] = use.get(pick, 0) + 1
    new_rows.append(row)
new_rows.append(pelagic)

labels = [
    "Nanhui (Shanghai)", "Zhejiang", "Jiangsu", "Fujian", "Jiangxi", "Hunan",
    "Sichuan", "Yunnan", "Guizhou", "Heilongjiang", "Jilin", "Liaoning",
    "The pelagic run",
]
lines = ["        {%s}, /* %s */" % (", ".join("%2d" % v for v in row), labels[r])
         for r, row in enumerate(new_rows)]
block = "\n".join(lines)

start = cur.index("visits[REGION_COUNT+1][9] = {") + len("visits[REGION_COUNT+1][9] = {")
end = cur.index("};", start)
cur = cur[:start] + "\n" + block + "\n    " + cur[end:]
Path("src/game/species_data.h").write_text(cur, encoding="utf-8")

print("coverage:", sorted(set(v for row in new_rows for v in row)))
print("invariants hold:", all(
    [cost[s] for s in new_rows[r]] == [cost[s] for s in base_rows[r]][:len(new_rows[r])] and
    [time[s] for s in new_rows[r]] == [time[s] for s in base_rows[r]][:len(new_rows[r])]
    for r in range(12)
))
for r, row in enumerate(new_rows):
    print(r, " ".join(names[i].split()[0] for i in row) if r else "tutorial nine")
