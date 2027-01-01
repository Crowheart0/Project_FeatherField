"""Isolated package/content checks for F09. Use the workspace version of the verifier."""
from pathlib import Path
import sys, tempfile, zipfile, json, hashlib
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'scripts'))
from check_reproduction import check_freshest
p=root/'dist/repaired-playtest/524030910003_王练文_Project.zip'
def sha(b):return hashlib.sha256(b).hexdigest()
report=dict(archive=sha(p.read_bytes()),rejected=[])
with tempfile.TemporaryDirectory(prefix='feather-package-test-') as folder, zipfile.ZipFile(p) as z:
    names=z.namelist()
    assert len(names)==len(set(names))
    assert not [name for name in names if name.endswith(('saves.bin','.mp4','.ram','.lock'))]
    assert all((Path(folder)/name).resolve().is_relative_to(Path(folder).resolve()) for name in names)
    z.extractall(folder)
    dst=Path(folder)/p.stem
    check_freshest(dst)
    manifest=dst/'SHA256SUMS.json'
    assert manifest.read_bytes()==(root/'SHA256SUMS.json').read_bytes()
    report['files']=len(names)-1
    for tag,fp in [('same size ROM edit',dst/'build/feather.gba'),
                   ('report changed',dst/'report.md'),('stale manifest',manifest),
                   ('unexpected RAM file',dst/'saves.bin')]:
        original=fp.read_bytes() if fp.exists() else None
        if fp==manifest:
            data=json.loads(original)
            data['build/feather.gba']='0'*64
            fp.write_text(json.dumps(data))
        elif original is not None:fp.write_bytes(original[:-1]+bytes([original[-1]^1]))
        else:fp.write_bytes(b'fixture')
        try:check_freshest(dst)
        except SystemExit as exc:report['rejected'].append([tag,str(exc)])
        else:raise AssertionError('accepted '+tag)
        if original is None:fp.unlink()
        else:fp.write_bytes(original)
    check_freshest(dst)
report['status']='PASS'
print(json.dumps(report,indent=2))
(root/'tests/reproduction/repaired-playtest/archive-checks.json').write_text(json.dumps(report,indent=2)+'\n')
