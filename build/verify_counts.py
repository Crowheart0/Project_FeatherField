from pathlib import Path
import re

d = Path('docs/test-cases.md').read_text(encoding='utf-8')
rows = re.findall(r'^\|\s*([A-Z][A-Z0-9-]*)\s*\|', d, re.M)
print('doc rows', len(rows), 'unique', len(set(rows)))
for line in d.splitlines()[:8]:
    if '项' in line:
        print(line)
for f in ['README.md', 'report.md']:
    t = Path(f).read_text(encoding='utf-8')
    for i, line in enumerate(t.splitlines(), 1):
        if '180' in line or '71 项' in line or '71项' in line:
            print(f, i, line[:120])
