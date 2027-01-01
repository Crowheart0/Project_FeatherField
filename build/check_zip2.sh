#!/bin/bash
cd /mnt/d/files/OS/final/524030910003_王练文_Project/524030910003_王练文_Project || exit 1
python3 - <<'PY'
import json, zipfile
z = zipfile.ZipFile("dist/524030910003_王练文_Project.zip")
name = next(n for n in z.namelist() if n.endswith('tests/results/results.json'))
res = json.loads(z.read(name))
bad = [r['id'] for r in res if r['status'] != 'PASS']
print('results entries', len(res), 'non-pass', bad)
print('root prefix', name.split('/')[0])
print('top dirs', sorted({n.split('/')[1] for n in z.namelist() if n.count('/') >= 1})[:10])
PY
ls -l demo.mp4 "dist/524030910003_王练文_Project.zip"
