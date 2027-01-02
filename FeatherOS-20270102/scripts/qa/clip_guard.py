"""Negative release checks. Work only inside disposable trees without recording."""
import sys, tempfile, os, json, hashlib, shutil, subprocess, argparse
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'scripts'))
from build_stamp import current,artifacts
from verify_demo import probe,verify
ap=argparse.ArgumentParser()
ap.add_argument('out',type=Path)
ap.add_argument('--old-build',type=Path)
ap.add_argument('--old-movie',type=Path)
a=ap.parse_args()
assert __debug__ and current(ROOT)
a.out.mkdir(exist_ok=False,parents=True)
proof={}
def expect(label,root,detail):
    try:verify(root)
    except ValueError as ex:
        assert detail in str(ex),ex
        proof[label]=str(ex)
        print('PASS',label,str(ex));return
    raise AssertionError(label)
with tempfile.TemporaryDirectory() as d:
    root=Path(d);(root/'build').mkdir();(root/'docs').mkdir()
    files=json.loads((ROOT/'build/inputs.json').read_text())
    for name in [*files['sources'],'build/inputs.json',*('build/'+x for x in files['sha256'])]:
        target=root/name;target.parent.mkdir(exist_ok=True,parents=True)
        shutil.copyfile(ROOT/name,target)
    assert current(root)
    expect('missing movie',root,'Missing demo.mp4')
    receipt=root/'docs/demo-evidence.json'
    movie=root/'demo.mp4'
    movie.write_bytes(b'bad clip')
    expect('missing receipt',root,'Missing capture record')
    receipt.write_text(json.dumps(dict(sha256='0'*64,build=artifacts(ROOT))))
    expect('changed clip',root,'Edited demo')
    try:probe(movie)
    except subprocess.CalledProcessError:proof['truncated']='decoder rejected invalid input'
    else:raise AssertionError('corrupted media accepted')
    if a.old_movie or a.old_build:
        assert a.old_movie and a.old_build
        old=artifacts(a.old_build)
        assert old['feather.gba']!=artifacts(ROOT)['feather.gba']
        shutil.copyfile(a.old_movie,movie)
        proof['old_meta']=probe(movie)
        with movie.open('rb') as f:sha=hashlib.file_digest(f,'sha256').hexdigest()
        receipt.write_text(json.dumps(dict(sha256=sha,build=old)))
        expect('old clip',root,'different build')
        proof['old_sha256']=sha
proof['current']=artifacts(ROOT)
(a.out/'result.json').write_text(json.dumps(proof,indent=2))
print('PASS',len(proof),'observations')
