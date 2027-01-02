"""正式程序，空白独立盘。领章时尚未和任何向导交谈。"""
from pathlib import Path
import sys,time,tempfile
sys.path.insert(0,str(Path.cwd()/'scripts'))
from qa.story_check import pic,press,check,save,Session,ready,title_load,done,fresh_stats
root=Path(sys.argv[1]);root.mkdir(exist_ok=False)
def move(s,path):
 for k in path:s.walk(dict(R='right',U='up',L='left',D='down')[k])
with tempfile.TemporaryDirectory() as temp:
 disk=Path(temp)/'early.ram'
 with Session(root/'before',disk) as s:
  ready(s);s.tap_to_phase('ret',7)
  move(s,'RRRUURU');s.press('a')
  pic(s,'discovery',phase=26,hide_found=1,hide_new=1,hide_pass=0,friends_0=0)
  s.press('b');save(s,0)
 with Session(root/'after',disk) as s:
  title_load(s);s.press('a');done(s);s.tap_to_phase('a',7)
  pic(s,'reload',phase=7,hide_found=1,hide_pass=0,map_x=6,map_y=1)
  move(s,'DLDDLLL');press(s,'a ret')
  pic(s,'survey',phase=1,hide_found=1,hide_pass=1,energy=9)
  for i in range(3):
   if s.state()['habitat']==1:break
   s.press('right')
  for i in range(3):
   if s.state()['selection']==0:break
   s.press('down')
  check(s,habitat=1,selection=0)
  s.start_watch(wanted=4);time.sleep(.25);s.lock_focus();s.until(lambda:s.state()['phase']==1)
  pic(s,'duck',phase=1,seen=8,energy=8,hide_pass=0)
  press(s,'tab b');move(s,'RRRUURU');s.press('a')
  pic(s,'repeat',phase=26,hide_pass=0,hide_new=0,hide_found=1)
  assert fresh_stats(s)['fault']==0
  print('PASS early lookout, cold boot, first survey, one discount, no duplicate')
