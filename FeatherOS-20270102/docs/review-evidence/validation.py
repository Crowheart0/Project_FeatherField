"""Test the evidence validator on temporary copies, and check scratch RAM locking."""
from pathlib import Path
import sys,json,tempfile,shutil,os,subprocess,time,signal
sys.path.insert(0,'scripts')
from verify_results import validate
from run import acquire_ram_lock,release_ram_lock
root=Path.cwd()
out=Path(__file__).resolve().parent
results={}
with tempfile.TemporaryDirectory() as work:
    dst=Path(work)
    src=root/'tests/results'
    meta=json.loads((src/'run.json').read_text())
    sub=meta['evidence']
    dest=dst/'tests/results'
    dest.mkdir(parents=True)
    for f in ('results.json','run.json','results.md','junit.xml'):shutil.copy(src/f,dest/f)
    (dst/'build').mkdir()
    for f in meta['sha256']:shutil.copy(root/'build'/f,dst/'build'/f)
    shutil.copytree(src/sub,dest/sub)
    def verify(tag):
        try:validate(dst)
        except ValueError as exc:results[tag]='rejected: '+str(exc).split(':')[0]
        else:results[tag]='accepted'
    verify('unmodified')
    logs=list((dest/sub).rglob('serial.log'))
    for kind in ('audio.wav','events.json'):
        for log in logs:(log.parent/kind).write_bytes(b'')
        verify('zero_all_'+kind)
        for log in logs:shutil.copy(src/(log.parent/kind).relative_to(dest),log.parent/kind)
    images=[p for p in (dest/sub).rglob('*') if p.suffix in ('.png','.ppm')]
    results['image_count']=len(images)
    for p in images:p.unlink()
    verify('no_images')
    p=logs[0];shutil.copy(src/p.relative_to(dest),p)
    p.write_text(p.read_text().replace('TEST CPU-01 PASS','TEST CPU-01 MISSING',1))
    verify('one_missing_boot_assertion')
with tempfile.TemporaryDirectory() as d:
    mem=Path(d)/'test.ram'
    log=Path(d)/'serial.txt'
    with log.open('w') as logfd:
        proc=subprocess.Popen([sys.executable,'scripts/run.py','--ram',str(mem),'--display','none','--audio','none'],stdout=logfd,stderr=subprocess.STDOUT)
        try:
            for _ in range(130):
                if 'READY ROM=' in log.read_text(errors='replace') or proc.poll()!=None:break
                time.sleep(.1)
            assert 'READY ROM=' in log.read_text(errors='replace'),log.read_text(errors='replace')[-250:]
            try:fd=acquire_ram_lock(mem)
            except RuntimeError:results['second_lock']='rejected'
            else:
                results['second_lock']='accepted'
                release_ram_lock(fd)
        finally:
            if proc.poll()==None:proc.terminate()
            proc.wait(timeout=10)
    fd=acquire_ram_lock(mem)
    release_ram_lock(fd);results['after_exit']='accepted'
    short=Path(d)/'truncated.ram'
    short.write_bytes(b'one')
    try:fd=acquire_ram_lock(short)
    except RuntimeError:results['short']='rejected'
    else:release_ram_lock(fd);results['short']='accepted'
print(results)
(out/'validation.json').write_text(json.dumps(results,indent=2)+'\n')
