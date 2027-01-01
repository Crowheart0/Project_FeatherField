from pathlib import Path
import sys,time,json
sys.path.insert(0,'scripts')
from qemu_session import Session
from device_audit import ready,capture
out=Path('build/creative-review')
def rec(s,tag):
    time.sleep(.15)
    v=s.state();r={k:v[k] for k in ['phase','map_x','map_y','encounter','wild_slot','flush_ticks','seen','selection','habitat','message','day','score']}
    print(tag,r,flush=True);capture(s,tag)
    (s.folder/(tag+'.json')).write_text(json.dumps(r,indent=2))
with Session(out/'perch') as s:
    ready(s)
    s.tap_to_phase('ret',7)
    s.walk('right',3);s.walk('up',2);s.walk('right',2)
    rec(s,'perch')
    s.tap_to_phase('a',1)
    rec(s,'perch-enter')
    s.observe();s.until(lambda:s.state()['phase']==1)
    s.tap_to_phase('tab',3);s.tap_to_phase('b',7);rec(s,'perch-again')
    s.tap_to_phase('a',1);s.press('a')
    rec(s,'perch-again-shoot')
with Session(out/'sea-snapshot') as s:
    ready(s);s.press('up');s.tap_to_phase('a',10);s.tap_to_phase('a',7)
    s.walk('right',3);s.walk('up',2);s.walk('right',4);s.walk('up')
    s.tap_to_phase('a',14);s.tap_to_phase('a',7);s.tap_to_phase('a',8);s.tap_to_phase('ret',15)
    s.until(lambda:s.state()['sea_clock']>80)
    v=[]
    for i in range(3):
        a=s.state()['sea_clock'];s.key('f5',70);s.until(lambda:s.log().count('EVENT SNAPSHOT SAVED')>i)
        b=s.state()['sea_clock']
        time.sleep(2.1)
        c=s.state()['sea_clock'];t=time.monotonic();s.key('f9',70)
        s.until(lambda:s.log().count('EVENT SNAPSHOT RESTORED')>i)
        time.sleep(.15);k=s.state()['sea_clock'];dt=time.monotonic()-t
        v.append(dict(atF5=[a,b],beforeF9=c,afterF9=k,elapsed=round(dt,4),excessTicks=round(k-b-60*dt,2)))
        print(v[-1],flush=True)
    (s.folder/'drift.json').write_text(json.dumps(v,indent=2))
