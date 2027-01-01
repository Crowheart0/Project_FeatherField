#!/bin/bash
cd /mnt/d/files/OS/final/524030910003_王练文_Project/524030910003_王练文_Project || exit 1
Z="dist/524030910003_王练文_Project.zip"
echo "== listing summary =="
python3 - "$Z" <<'PY'
import sys, zipfile, json
z = zipfile.ZipFile(sys.argv[1])
names = z.namelist()
print('files', len(names))
for key in ['demo.mp4', 'demand.txt', 'README.md', 'report.md', 'tests/results/results.json',
            'tests/results/results.md', 'build/feather.gba', 'build/kernel.elf', 'build/music.pcm']:
    print(key, any(n.endswith(key) for n in names))
res = json.loads(z.read('tests/results/results.json'))
bad = [r['id'] for r in res if r['status'] != 'PASS']
print('results entries', len(res), 'non-pass', bad)
print('sections', sorted({n.split('/')[0] for n in names})[:8])
PY
echo "== identity =="
grep -c "524030910003" README.md report.md | tr '\n' ' '; echo
grep -c "待填写" README.md report.md | tr '\n' ' '; echo
