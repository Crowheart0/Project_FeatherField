"""Reproduce the one-pass problem with live controller input, no memory writes."""
import json,sys,time
from pathlib import Path
sys.path.insert(0,'scripts')
from qemu_session import Session
from device_audit import ready,capture
out=Path(__file__).resolve().parent
records={}
def log(s,tag):
    time.sleep(.3)
    v=s.state()
    records[tag]={k:v[k] for k in 'phase region day energy alert seen location selection habitat score challenge_slot challenge_done trip_hits tide_pass map_x map_y'.split()}
    print(tag,records[tag],flush=True)
    capture(s,tag).save(out/(tag+'.png'))
    (out/'tide.json').write_text(json.dumps(records,indent=2)+'\n')
def refill(s):
    s.tap_to_phase('tab',3);s.tap_to_phase('b',7)
    s.travel(0)
    s.walk('right',3);s.walk('up',2);s.walk('right',4);s.walk('up');s.walk('right',3)
    s.press('a')
    assert s.state()['tide_pass']
    s.travel(0)
    if s.state()['energy']==1:
        s.tap_to_phase('a',8)
        for i in range(8):s.press('a')
        s.tap_to_phase('a',7)
        s.tap_to_phase('a',8);s.tap_to_phase('ret',1)
    else:
        s.walk('right',3)
        s.tap_to_phase('a',1)
def select(s,i):
    for _ in range(3):
        if s.state()['habitat']==i//3:break
        s.press('right')
    for _ in range(3):
        if s.state()['selection']==i%3:break
        s.press('down')
def shoot(s,i):
    select(s,i);s.observe()
    s.until(lambda:s.state()['phase']==1)
with Session('build/postbook-review/tide') as s:
    ready(s);s.start_field()
    shoot(s,0);shoot(s,1);refill(s);shoot(s,8);refill(s)
    assert s.state()['energy']==2
    s.tap_to_phase('tab',3);s.tap_to_phase('up',23)
    for _ in range(3):s.press('down')
    s.press('a');log(s,'tide-plan')
    s.tap_to_phase('b',3);s.tap_to_phase('tab',1)
    shoot(s,3);select(s,6);s.press('a');log(s,'tide-tired')
    refill(s);shoot(s,6);log(s,'tide-refill')
