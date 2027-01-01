import re

lines = open("src/game/species_data.h", encoding="utf-8").read().splitlines()
entries = []
for line in lines:
    m = re.match(r'\s*\{\s*"([^"]+)",\s*"([^"]+)",\s*"([^"]*)",\s*(\d+),\s*(\d+),\s*(\d+)\s*\}', line)
    if m:
        entries.append((m.group(1), int(m.group(4)), int(m.group(5)), int(m.group(6))))
for i, (name, cost, rarity, tail) in enumerate(entries):
    print("%2d cost=%d rar=%d tail=%d %s" % (i, cost, rarity, tail, name))
print("count", len(entries))
