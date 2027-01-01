from pathlib import Path
import sys,time,tempfile,json
sys.path.insert(0,'scripts')
from qemu_session import Session
from device_audit import ready,capture
from upgrade_cases import title_load
out=Path('build/creative-review')
def read(s,tag):
    time.sleep(.25)
    s.until(lambda:not s.state()['render_busy'],timeout=4)
    v=s.state()
    result={k:v[k] for k in ['phase','menu_screen','menu_row','pause_return','day','score','seen','region','atlas_seen','sea_day','sea_clock','save_slots_0','save_slots_1']}
    result['displayDay']=v['save_slots_0']>>16&15
    print(tag,result,flush=True)
    capture(s,tag)
    (s.folder/(tag+'.json')).write_text(json.dumps(result,indent=2))
def open_save(s):
    s.press('down');s.press('a')
    s.until(lambda:s.state()['menu_screen']==1,timeout=4)
with tempfile.TemporaryDirectory(prefix='feather-review-') as tmp:
    ram=Path(tmp)/'isolated.bin'
    with Session(out/'field',ram) as s:
        ready(s);s.start_field();s.observe()
        s.until(lambda:s.state()['phase']==1)
        s.tap_to_phase('esc',13);open_save(s);s.press('a');s.until(lambda:s.state()['menu_screen']==0)
        read(s,'written')
    with Session(out/'cover',ram) as s:
        title_load(s);read(s,'before')
        s.press('b');read(s,'cancelled')
        if s.state()['phase']==13 and s.state()['menu_screen']==0:
            open_save(s)
            s.press('a');read(s,'after-one-A')
    with Session(out/'reopen',ram) as s:
        title_load(s);read(s,'after-restart')
        s.press('a');s.until(lambda:s.state()['menu_screen']==0,timeout=5);s.press('a')
        read(s,'actual-progress')
with Session(out/'sea') as s:
    ready(s)
    s.press('up');s.tap_to_phase('a',10);s.tap_to_phase('a',7)
    s.walk('right',3);s.walk('up',2);s.walk('right',4);s.walk('up')
    s.tap_to_phase('a',14);s.tap_to_phase('a',7);s.tap_to_phase('a',8)
    s.tap_to_phase('ret',15)
    print('seed',s.state()['random_state'],flush=True)
    for i in [2,3]:
        s.press('b');s.until(lambda:s.state()['sea_day']==i)
    read(s,'night')
    s.tap_to_phase('esc',13);open_save(s);s.press('a')
    s.until(lambda:s.state()['menu_screen']==0)
    s.press('down');s.press('down');s.press('a')
    s.until(lambda:s.state()['menu_screen']==2)
    read(s,'night-slot')
    s.press('a');s.until(lambda:s.state()['menu_screen']==0)
    s.tap_to_phase('a',15)
    read(s,'night-reload')
    s.until(lambda:s.state()['phase']==2,timeout=22)
    read(s,'passive-score')
