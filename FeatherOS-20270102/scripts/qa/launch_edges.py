"""Lock a disposable test drive before starting any process."""
import os,tempfile,sys,shutil,json,hashlib,subprocess
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from run import acquire_ram_lock,release_ram_lock,RAM_BYTES
from device_audit import ready
from qemu_session import Session
def refuse(path,reason):
    try:fd=acquire_ram_lock(path)
    except RuntimeError as e:
        assert reason in str(e),str(e)
    else:release_ram_lock(fd);raise AssertionError('unexpected writable copy '+str(path))
    print('Rejected',path.name,reason)
out=Path(sys.argv[1]);out.mkdir(exist_ok=False)
with tempfile.TemporaryDirectory() as tmp:
    p=Path(tmp)/'image.ram'
    with Session(out/'owner',p) as s:
        ready(s)
        hard=p.with_suffix('.hard');hard.hardlink_to(p)
        soft=p.with_suffix('.soft');soft.symlink_to(p)
        for name in (p,soft,hard):refuse(name,'already running')
        assert not s.stats()['fault']
    with Session(out/'again',hard) as s:ready(s)
    for n in (RAM_BYTES-1,RAM_BYTES+1):
        with p.open('r+b') as f:f.truncate(n)
        refuse(p,'too short' if n<RAM_BYTES else 'too long')
        assert p.stat().st_size==n
print('PASS aliases, release and size boundaries')
