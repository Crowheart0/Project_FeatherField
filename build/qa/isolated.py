from qa.release import *
records=[]
with tempfile.TemporaryDirectory() as work:
 old=Path(work)
 for deb in Path('build/qa/apt82/pkgs').glob('*.deb'):subprocess.run(['dpkg-deb','-x',str(deb),str(old)],check=True)
 for name,cases in [('8.2',['INPUT-04','VOYAGE-04']),('current',['COLLECT-01','INPUT-04'])]:
    env=dict(os.environ)
    if name=='8.2':
        env.update(PATH=str(old/'usr/bin')+':'+env['PATH'],LD_LIBRARY_PATH=':'.join(str(p.parent) for p in old.rglob('libfuse3.so.3*')),QEMU_MODULE_DIR=str(old/'usr/lib/x86_64-linux-gnu/qemu'))
    ver=subprocess.check_output(['qemu-system-arm','--version'],env=env,text=True).splitlines()[0]
    for cid in cases:
        r=subprocess.run([sys.executable,'scripts/test.py','--case',cid],env=env,capture_output=True,text=True)
        records.append(dict(version=ver,case=cid,code=r.returncode,log=(r.stdout+r.stderr)[-500:]))
        print(cid,r.returncode,flush=True)
        Path('tests/candidates/isolated.json').write_text(json.dumps(records,indent=2))
