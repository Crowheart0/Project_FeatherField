"""Long PL041 and SP804 checks. Store counters and windows instead of a whole 72-minute recording."""
import array, json, math, os, shutil, tempfile, time, wave
from pathlib import Path
from qemu_session import Session, ROOT
from device_audit import ready, fresh_stats
from upgrade_cases import previous_disk, title_load, import_slot
from fieldbook_cases import dock


def stats(log):
    for line in log.splitlines():
        if line.startswith('STAT ') and ' seen=' in line:
            yield {k:int(v) for k,v in (x.split('=') for x in line.split()[1:])}


def save_logs(src,out):
    for name in ['serial.log','events.json','qemu.log']:
        if (src/name).exists():shutil.copyfile(src/name,out/name)


def q34(out):
    # Virtual devices and the actual ARM main loop run continuously. No
    # editing the timer or guest RAM. Set FEATHER_WALL_TIME=1 for real time.
    accelerated=os.getenv('FEATHER_WALL_TIME')!='1'
    extra=['-icount','shift=8,sleep=off'] if accelerated else []
    with tempfile.TemporaryDirectory() as d:
        src=Path(d)
        try:
            with Session(src,extra=extra) as s:
                t0=time.monotonic()
                s.until(lambda: s.stats().get('ins',0)>100000,timeout=90)
                prev=s.stats()['us']
                elapsed=0
                trigger=0
                while elapsed<4330_000_000:
                    assert time.monotonic()-t0<5400,'72 min timer timeout'
                    st=s.stats()
                    assert st and not st['fault'] and s.proc.poll() is None
                    elapsed+=(st['us']-prev)&0xffffffff
                    prev=st['us']
                    if elapsed>=trigger:
                        s.set_keys({'down'},True)
                        time.sleep(.14)
                        s.set_keys({'down'},False)
                        trigger=elapsed+(4 if elapsed>4260_000_000 else 50)*1000000
                        (out/'clock.txt').write_text(str((elapsed,st)))
                    time.sleep(.25 if accelerated else 1)
        finally:
            save_logs(src,out)
        data=list(stats((out/'serial.log').read_text()))
        wrap=[n for n in range(1,len(data)) if data[n]['us']<data[n-1]['us']]
        assert len(wrap)==1,wrap
        i=wrap[0]
        assert all(0<((b['us']-a['us'])&0xffffffff)<2000000 and b['audio']>a['audio'] and
                   b['loops']>a['loops'] and not b['fault'] for a,b in zip(data,data[1:]))
        assert data[i-1]['frames']>data[0]['frames'] and data[-1]['frames']>data[i]['frames']
        assert data[-1]['playing'] and not data[-1]['kmask']
        return dict(virtual_s=round(elapsed/1e6,2),accelerated=accelerated,wall_s=round(time.monotonic()-t0,2),
                    reports=len(data),before=data[i-1],after=data[i],last=data[-1])
