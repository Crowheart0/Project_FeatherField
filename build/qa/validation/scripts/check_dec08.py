#!/usr/bin/env python3
"""Real input/QMP smoke checks for complete frames and monotonic seawatch time."""
import json,time,hashlib
from PIL import Image
from qemu_session import Session,ROOT
out=ROOT/'tests/dec08';out.mkdir(exist_ok=True)
def capture(s,name):
    Image.open(s.screenshot(name+'.ppm')).save(out/(name+'.png'))
def signed(x):return x-2**32 if x>=2**31 else x
with Session(ROOT/'build/dec08-session') as s:
    s.until(lambda:s.stats().get('phase')==0)
    # Cover gift is reachable without cheating or adding an inventory item.
    s.press('down');s.press('down');s.tap_to_phase('z',18)
    assert s.state()['about_gift']==1
    s.tap_to_phase('z',17);s.tap_to_phase('x',0)
    s.press('down');s.tap_to_phase('z',10)
    stable=0
    for i in range(16):
        s.press('down' if i<8 else 'up')
        # The header must remain intact while only the cursor changes.
        im=Image.open(s.screenshot('route.ppm'))
        if i==0:header=im.crop((20,36,620,73)).tobytes()
        else:assert im.crop((20,36,620,73)).tobytes()==header
        stable+=1
    while s.state()['route_cursor']!=9:s.press('right')
    s.tap_to_phase('z',7);capture(s,'heilongjiang')
    s.tap_to_phase('z',8)
    for i in range(4):s.press('z')
    capture(s,'local-npc')
    s.tap_to_phase('x',7)
    s.travel(0)
    s.walk('right',3);s.walk('up',2);s.walk('right',4);s.walk('up')
    s.tap_to_phase('z',14);s.tap_to_phase('z',7)
    assert s.state()['map_book']==12
    s.tap_to_phase('z',8);s.tap_to_phase('ret',15)
    s.until(lambda:s.state()['sea_clock']>5)
    begin=s.state();start=time.monotonic()
    time.sleep(3.0);after=s.state();elapsed=time.monotonic()-start
    delta=after['sea_clock']-begin['sea_clock']
    assert begin['sea_day']==after['sea_day']==1
    assert elapsed*45<delta<elapsed*75,(elapsed,delta,begin,after)
    s.set_keys({'right'},True);time.sleep(.5);s.set_keys({'right'},False)
    right=s.state();s.set_keys({'left'},True);time.sleep(.5);s.set_keys({'left'},False)
    left=s.state();assert signed(right['sea_pan'])>signed(left['sea_pan'])
    s.press('esc');s.until(lambda:s.state()['phase']==13)
    frozen=s.state()['sea_clock'];time.sleep(1.2)
    assert s.state()['sea_clock']==frozen
    s.tap_to_phase('x',15)
    for i in range(8):
        s.press('z')
        if s.state()['sea_mark_ticks']:break
    capture(s,'sea-watch')
    # Skip via normal B, then let an entire final timed watch expire on its own.
    s.press('x');s.press('x')
    s.until(lambda:s.state()['sea_day']==3)
    s.until(lambda:s.state()['phase']==2,timeout=22)
    capture(s,'sea-results')
    assert not s.stats().get('fault',0)
    result={'route_frames':stable,'timer_seconds':elapsed,'timer_ticks':delta,
            'pan_right':signed(right['sea_pan']),'pan_left':signed(left['sea_pan']),
            'pause_stopped_timer':True,'night_session_completed':True,
            'about_gift':s.state()['about_gift'],
            'sha256_rom':hashlib.sha256((ROOT/'build/feather.gba').read_bytes()).hexdigest()}
    (out/'acceptance.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result),flush=True)
