from pathlib import Path
from hashlib import sha256
import json,zipfile
root=Path.cwd();stem='524030910003_王练文_Project';archive=root/'dist'/(stem+'.zip')
def read(name):return json.loads((root/name).read_text(encoding='utf8'))
suite=read('tests/results/results.json')
clean=read('tests/reproduction/results.json')
assert len(suite)==len(clean)==40
assert len({r['id'] for r in suite})==40 and {r['id'] for r in suite}=={r['id'] for r in clean}
assert all(r['status']=='PASS' for r in suite+clean)
g10=read('tests/collection/summary.json');g11=read('tests/journey/summary.json')
repro=read('tests/reproduction/summary.json')
assert g10['status']==g11['status']==repro['status']=='PASS'
assert [s['atlas_seen'].bit_count() for s in g11['stops']]==[9,12,15,18,21,24,25,26,27,28,29,30]
assert g11['stops'][-1]['cleared_mask']==4095 and g10['final']['score']==76 and g10['final']['stamps']==7
assert g11['stops'][-1]['boss_mask']==sum(1<<i for i in (2,5,8,11))
assert g11['stops'][-1]['atlas_seen']==(1<<30)-1 and not any(s['assist'] for s in g11['stops'])
for name,pair in repro['reproducible_sha256'].items():
 assert pair['original']==pair['clean']==g10['sha256'][name]==sha256((root/name).read_bytes()).hexdigest(),name
assert g11['sha256_rom']==g10['sha256']['build/feather.gba']
with zipfile.ZipFile(archive) as z:
 raw=z.read(stem+'/SHA256SUMS.json');manifest=json.loads(raw)
 assert set(z.namelist())=={stem+'/'+n for n in (*manifest,'SHA256SUMS.json')}
 assert not any(n.lower().endswith('.mp4') for n in manifest)
 assert 'tests/visual/province-journey.png' in manifest and 'tests/journey/summary.json' in manifest
 for music in ('nature-loop','lake-reeds','mountain-echo','snow-bells'):
  assert 'resources/music/'+music+'.wav' in manifest
 for n,v in manifest.items():
  assert sha256(z.read(stem+'/'+n)).hexdigest()==sha256((root/n).read_bytes()).hexdigest()==v,n
 (root/'SHA256SUMS.json').write_bytes(raw)
print(f'PASS {len(manifest)} archive entries, 40+40 tests, full twelve-stop route, 4 bosses, 30/30 atlas, identical source rebuild.')
print(archive)
