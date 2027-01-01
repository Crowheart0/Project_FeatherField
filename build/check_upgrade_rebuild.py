from pathlib import Path
import shutil,hashlib,tempfile,subprocess,json
with tempfile.TemporaryDirectory(prefix='feather-clean-') as tmp:
    base=Path(tmp)
    for name in ['src','scripts','resources','docs']:
        shutil.copytree(name,base/name,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
    (base/'tests').mkdir()
    for p in Path('tests').iterdir():
        if p.is_file() and p.suffix in ('.c','.h','.json','.py'):shutil.copyfile(p,base/p)
    subprocess.run(['python3','scripts/build.py'],cwd=base,check=True)
    meta=json.loads(Path('tests/results/run.json').read_text())
    matched={f:hashlib.sha256((base/'build'/f).read_bytes()).hexdigest()==d for f,d in meta['sha256'].items()}
    print(matched,flush=True)
    assert all(matched.values())
    for case in ['BOOT-01','IMPORT-03','RADIO-01','VOYAGE-04']:
        subprocess.run(['python3','scripts/test.py','--case',case],cwd=base,check=True)
        rows=json.loads((base/'tests/single'/case/'results.json').read_text())
        assert len(rows)==1 and rows[0]['id']==case and rows[0]['status']=='PASS'
    print('Clean source rebuild and four independent sessions verified.')
