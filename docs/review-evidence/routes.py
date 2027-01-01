"""From project root run python3 docs/review-evidence/routes.py. Only temporary disks."""
import json,sys,tempfile,time
from pathlib import Path
sys.path.insert(0,'scripts')
from qemu_session import Session
from device_audit import ready,capture
from upgrade_cases import fixture,title_load,import_slot
out=Path(__file__).resolve().parent
scratch=Path('build/postbook-review')
data={}
def snap(s,key):
    time.sleep(.32)
    st=s.state()
    keys='phase region trip_region time day habitat selection energy seen guide_step guide_seen reward_flags friends_0 friends_1 reminder reminder_map book_region book_page score record_count challenge_slot challenge_done trip_hits visits_0 season weather trail_mode menu_row menu_screen reply sea_route sea_day sea_clock'
    data[key]={k:st[k] for k in keys.split()}
    capture(s,key).save(out/(key+'.png'))
    (out/'routes.json').write_text(json.dumps(data,indent=2)+'\n')
    print(key,st['phase'],st['day'],st['reminder'],st['friends_0'],st['friends_1'],flush=True)
def book(s,i):
    s.tap_to_phase('tab',3);s.tap_to_phase('up',23)
    for _ in range(i):s.press('down')
def close_book(s,back):
    s.tap_to_phase('b',3);s.tap_to_phase('tab',back)
with tempfile.TemporaryDirectory() as d:
    path=Path(d)/'old.ram'
    fixture(path)
    with Session(scratch/'import',path) as s:
        title_load(s);import_slot(s,0)
        book(s,2);snap(s,'legacy-guide')
        s.tap_to_phase('b',3);s.tap_to_phase('ret',19);snap(s,'legacy-gift')
with Session(scratch/'book') as s:
    ready(s);s.start_field()
    s.observe();s.until(lambda:s.state()['phase']==1)
    s.tap_to_phase('tab',3);s.tap_to_phase('b',7);s.tap_to_phase('a',8)
    for i in range(5):s.press('a')
    snap(s,'offer')
    s.tap_to_phase('tab',1)
    book(s,2);snap(s,'scheduled');close_book(s,1)
    s.press('down')
    s.observe();s.until(lambda:s.state()['phase']==1)
    book(s,2);snap(s,'early');close_book(s,1)
    s.tap_to_phase('esc',13);s.until(lambda:s.state()['menu_screen']==0)
    s.press('up');snap(s,'quit-menu')
    s.key('a',80);time.sleep(.85)
    snap(s,'quit-result')
with Session(scratch/'plans') as s:
    ready(s);s.start_field()
    book(s,3);s.press('a');snap(s,'plan-here');close_book(s,1)
    s.tap_to_phase('tab',3);s.tap_to_phase('b',7)
    book(s,3);snap(s,'plan-on-map');close_book(s,7)
    s.tap_to_phase('a',8);s.tap_to_phase('ret',1)
    s.tap_to_phase('ret',22);snap(s,'restart-card');s.tap_to_phase('a',1);snap(s,'restart')
with Session(scratch/'ship') as s:
    ready(s);s.press('up');s.tap_to_phase('a',10);s.tap_to_phase('a',7)
    s.walk('right',3);s.walk('up',2);s.walk('right',4);s.walk('up')
    s.tap_to_phase('a',14);s.tap_to_phase('a',7);s.tap_to_phase('a',8)
    s.press('a');s.press('a');s.press('right')
    for _ in range(3):s.press('a')
    snap(s,'offshore')
    s.press('left');s.press('a');snap(s,'reread')
    s.tap_to_phase('ret',15);snap(s,'sail')
