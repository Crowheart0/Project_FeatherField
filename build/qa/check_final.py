import json, hashlib, zipfile, tempfile, subprocess, sys
from collections import Counter
from pathlib import Path
from check_reproduction import check_freshest,check_docs,sha
from verify_results import validate
z,=Path('dist/photo-playtest').glob('*.zip')
with tempfile.TemporaryDirectory(prefix='feather-final-') as temp:
    with zipfile.ZipFile(z) as f:
        assert f.testzip() is None
        assert not any(s.endswith(('saves.bin','saves.bin.lock','.ram','.mp4')) for s in f.namelist())
        assert len(set(f.namelist()))==len(f.namelist())
        assert all(Path(temp,i).resolve().is_relative_to(Path(temp).resolve()) for i in f.namelist())
        f.extractall(temp)
    p,=Path(temp).iterdir()
    check_freshest(p)
    assert (p/'SHA256SUMS.json').read_bytes()==Path('SHA256SUMS.json').read_bytes()
    assert check_docs(p)==245
    validate(p)
    data=json.loads((p/'tests/verification/index.json').read_text(encoding='utf8'))
    tests=data['tests']
    assert len(tests)==len(set(r['id'] for r in tests))==295
    verdicts=Counter(r['status'] for r in tests)
    assert [(r['id'],r['status']) for r in tests if r['status']!='PASS']==[('Q40','PARTIAL')]
    for k,v in tests[-1]['actual']['rebuild']['reproducible_sha256'].items():
        assert v['clean']==v['original']==sha(p/k)
    for filename in ['index.md','index.json']:
        assert (p/'tests/verification'/filename).is_file()
    result=subprocess.run([sys.executable,'scripts/verify_all.py','--summary'],cwd=p,capture_output=True,text=True)
    assert result.returncode==1 and '295 IDs' in result.stdout, (result.stdout,result.stderr)
    assert json.loads((p/'tests/verification/index.json').read_text(encoding='utf8'))==data
    print('VERIFIED',z,z.stat().st_size,sha(z),verdicts)
