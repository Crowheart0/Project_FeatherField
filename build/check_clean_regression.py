"""Rebuild with only sources, manifests and resources in a new Linux directory."""
import sys, tempfile, shutil, subprocess, json
from pathlib import Path
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'scripts'))
from build_stamp import inputs,test_inputs,artifacts
with tempfile.TemporaryDirectory(prefix='feather-rebuild-') as d:
    dst=Path(d)
    for name in [*inputs(root),*test_inputs(root),'scripts/verify_results.py']:
        (dst/name).parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(root/name,dst/name)
    assert not (dst/'build').exists() and not (dst/'saves.bin').exists()
    subprocess.run([sys.executable,'scripts/test.py','--case','GBA-01'],cwd=dst,check=True)
    subprocess.run([sys.executable,'scripts/verify_results.py','--case','GBA-01'],cwd=dst,check=True)
    assert artifacts(root)==artifacts(dst)
    print('Clean rebuild verified, all four artifacts identical')
    out=root/'tests/reproduction'
    out.mkdir(exist_ok=True)
    result=json.loads((dst/'tests/single/GBA-01/results.json').read_text())
    (out/'clean-source.json').write_text(json.dumps(dict(sha256=artifacts(dst),case=result[0]['id'],status=result[0]['status'],actual=result[0]['actual']),indent=2)+'\n')
