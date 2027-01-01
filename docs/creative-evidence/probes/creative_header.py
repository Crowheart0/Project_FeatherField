from pathlib import Path
import sys,time,json
sys.path.insert(0,'scripts')
from qemu_session import Session
from device_audit import ready,capture
from PIL import ImageChops
out=Path('build/creative-review/header')
with Session(out) as s:
    ready(s);s.press('up');s.tap_to_phase('a',10);s.tap_to_phase('a',7)
    s.walk('right',3);s.walk('up',2);s.walk('right',4);s.walk('up')
    time.sleep(.8)
    s.tap_to_phase('tab',3);s.tap_to_phase('b',7)
    top=(20,36,620,76)
    ref=capture(s,'baseline').crop(top)
    s.walk('right')
    print('position',s.state()['map_x'],s.state()['map_y'],flush=True)
    s.until(lambda:s.state()['flush_ticks']<1680)
    def diff(tag):
        cur=capture(s,tag).crop(top)
        d=ImageChops.difference(cur,ref)
        print(tag,'count=',sum(a!=b for a,b in zip(cur.getdata(),ref.getdata())),d.getbbox(),'ticks=',s.state()['flush_ticks'],flush=True)
    diff('after-flight')
    time.sleep(1)
    diff('later')
    s.tap_to_phase('tab',3);s.tap_to_phase('b',7)
    diff('after-repaint')
    s.walk('left');s.tap_to_phase('a',14);s.tap_to_phase('a',7);s.tap_to_phase('a',8);s.tap_to_phase('ret',15)
    s.until(lambda:s.state()['sea_clock']>852)
    start=s.state()['sea_clock']
    s.key('f5',70);s.until(lambda:'EVENT SNAPSHOT SAVED' in s.log())
    e=s.state()['sea_clock'];capture(s,'before-restore')
    s.until(lambda:s.state()['sea_day']==2 and s.state()['sea_clock']>118)
    t=time.monotonic();s.key('f9',70);s.until(lambda:'EVENT SNAPSHOT RESTORED' in s.log());time.sleep(.18)
    v=s.state()
    print('saved at watch1',start,e,'RESTORED elapsed',time.monotonic()-t,'day',v['sea_day'],'clock',v['sea_clock'],flush=True)
    capture(s,'restored')
