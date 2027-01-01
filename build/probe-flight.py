import sys,time
sys.path.insert(0,'scripts')
from qemu_session import Session,ROOT
with Session(ROOT/'build/flight-probe') as s:
 s.until(lambda:s.stats().get('phase')==0)
 s.key('ret',140);s.until(lambda:s.stats().get('phase')==1)
 s.start_watch(wanted=6)
 s.until(lambda:s.state()['flight_ticks']>=4)
 print('framing',s.state()['bird_x'],flush=True)
 s.frame_bird()
 print('meter',s.state()['focus_pos'],flush=True)
 print('result',s.lock_focus()['score'],flush=True)
