from pathlib import Path
import sys,time,json
sys.path.insert(0,'scripts')
from qemu_session import Session
from device_audit import ready,capture
out=Path('build/creative-review/quiet')
trace=[]
with Session(out) as s:
    def check(tag):
        time.sleep(.18)
        v=s.state()
        r={k:v[k] for k in ['map_x','map_y','phase','encounter','wild_slot','flush_ticks','tide_pass','sea_pan','productive_legs','observations','seen','score','badges','sea_gift','random_state']}
        trace.append((tag,r));print(tag,r,flush=True)
        capture(s,tag)
    ready(s)
    s.press('up');s.tap_to_phase('a',10);s.tap_to_phase('a',7)
    s.walk('right',3);s.walk('up',2);s.walk('right',4)
    check('at-9-2');s.press('a');check('9-2-A');s.tap_to_phase('b',7)
    s.walk('up');s.walk('right');check('at-10-1');s.press('a');check('10-1-A');s.tap_to_phase('b',7)
    s.walk('right',2);check('at-12-1');s.press('a');check('12-1-A')
    s.walk('left',3);s.tap_to_phase('a',14);s.tap_to_phase('a',7);s.tap_to_phase('a',8)
    s.press('a');s.press('a');s.press('right')
    s.tap_to_phase('ret',15);assert s.state()['sea_route']==1
    check('start')
    start=time.monotonic();events=[];inputs=0
    while time.monotonic()-start<53:
        st=s.state()
        if st['phase']==2:break
        assert st['sea_pan']==0 and st['phase']==15
        if st['observations']>len(events):events.append([st['sea_day'],st['sea_clock'],st['sea_mark_id']])
        s.key('a',70);inputs+=1
        time.sleep(.196)
    check('finish')
    print('interval .196s + overhead, count',inputs,'recorded',events,flush=True)
    (out/'trace.json').write_text(json.dumps(dict(trace=trace,inputs=inputs,hits=events),indent=2))
