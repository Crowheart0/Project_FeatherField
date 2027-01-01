import re

s = open('src/game/species_data.h', encoding='utf-8').read()
rows = re.findall(r'\{\s*"([^"]+)",\s*"([^"]+)",\s*"([^"]+)",\s*(\d+),\s*(\d+),\s*(\d+)\}', s)
for i, r in enumerate(rows):
    print(i, r[0], '| cost', r[3], 'rar', r[4], 'time', r[5])
print('total', len(rows))

m = re.search(r'visits\[REGION_COUNT\+1\]\[9\] = \{(.*?)\};', s, re.S)
print('visits block found:', bool(m))
