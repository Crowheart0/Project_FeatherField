#!/usr/bin/python3
"""Run from the built root. Creates fresh temporary RAM only. No memory injection."""
from pathlib import Path
import sys, json, time, hashlib, tempfile, traceback, subprocess
sys.path.insert(0,str(Path.cwd()/'scripts'))
from qemu_session import Session
from device_audit import capture,ready,fresh_stats
from fieldbook_cases import menu,done,slot_bytes
from upgrade_cases import title_load
from qa.device import book,snap
from qa.journey import photograph,route_data

def press(s,keys):
    for k in keys.split():s.press(k)
def digest(data):
    return hashlib.sha256(data).hexdigest()
def log(s,tag):
    s.until(lambda:not s.state()['render_busy'])
    time.sleep(.32)
    a=s.state()
    im=capture(s,tag)
    r={k:a[k] for k in 'phase region map_book trip_region seen day time score visits_0 reminder reminder_map friends_0 region_seen_0 region_seen_1 menu_screen menu_row save_slots_0 save_request record_count unlocked assist'.split()}
    v=a['save_slots_0']
    if v>>31:r['slot']=dict(region=(v>>8)&255,day=(v>>16)&15,score=(v>>20)&2047,count=v&255)
    r['slot_hash']=digest(slot_bytes(s.ram))
    r['stat']=fresh_stats(s)
    assert r['stat']['fault']==0
    r['monitor_pixels']=digest(im.crop((0,461,640,480)).tobytes())
    results[tag]=r
    print(tag,' '.join(str(a[k]) for k in 'phase region trip_region seen day score reminder menu_screen save_slots_0'.split()),r.get('slot',''),r['slot_hash'][:10],r['monitor_pixels'][:10],flush=True)
    return r

def slot(s,ram):
    ready(s);s.start_field()
    menu(s,1);s.until(lambda:not s.state()['save_request'])
    log(s,'empty')
    snap(s);time.sleep(.32)
    press(s,'b b')
    assert s.state()['phase']==1
    s.observe()
    assert s.state()['record_count']==1
    menu(s,1);s.press('a');done(s)
    v=log(s,'saved-new')
    assert v['save_slots_0']>>31
    snap(s,True)
    time.sleep(.35)
    w=log(s,'restored')
    assert w['slot_hash']==v['slot_hash']
    s.press('a')
    s.until(lambda:not s.state()['save_request'] and s.state()['menu_screen'] not in (3,4,6,7))
    z=log(s,'after-one-A')
    assert w['slot']==v['slot'] and w['menu_screen']==1
    assert z['slot_hash']==v['slot_hash'] and z['menu_screen']==10
    print('PASS old empty list refresh and mandatory confirmation')
def confirmed(s,ram):
    ready(s);s.start_field();menu(s,1);s.press('a');done(s)
    press(s,'down a');s.until(lambda:s.state()['menu_screen']==1);s.press('a')
    assert log(s,'old-confirm')['menu_screen']==10
    snap(s);time.sleep(.35);press(s,'b b b');assert s.state()['phase']==1
    s.observe();menu(s,1);press(s,'a ret');done(s)
    new=log(s,'new-record');assert new['slot']['count']==1
    snap(s,True);time.sleep(.35)
    assert log(s,'refreshed')['menu_screen']==1
    s.press('ret');a=log(s,'ignored-enter')
    assert a['slot_hash']==new['slot_hash'] and a['slot']==new['slot']
    print('PASS old confirmation invalidated')
def monitor(s,ram):
    ready(s);s.start_field();s.key('f10',90)
    s.until(lambda:'EVENT MONITOR' in s.log())
    log(s,'before')
    s.key('p',90);s.until(lambda:'EVENT MUSIC' in s.log())
    snap(s)
    time.sleep(2)
    a=log(s,'paused-and-saved')
    assert a['monitor_pixels']!=results['before']['monitor_pixels']
    assert a['stat']['playing']==0 and a['stat']['snapshot']==1
    s.key('f10',80);time.sleep(.3);s.key('f10',80)
    s.until(lambda:s.log().count('EVENT MONITOR')>=3)
    log(s,'refresh')
def dusk(s,ram):
    ready(s);s.start_field()
    press(s,'b b')
    assert s.state()['day']==3
    book(s);s.tap_to_phase('tab',1)
    a=log(s,'dusk-booked')
    assert a['reminder']
    s.tap_to_phase('b',2);s.tap_to_phase('b',7)
    press(s,'tab up down down')
    log(s,'after-end')
    press(s,'b b a ret')
    log(s,'new-trip')
    press(s,'b b')
    assert log(s,'next-dusk')['reminder']==0 and results['new-trip']['reminder']==0 and results['after-end']['reminder']==0
def across(s,ram):
    ready(s);s.start_field()
    row=route_data(ram.parent)[0]
    for i in (0,3,6):photograph(s,i,0,False,False,row)
    assert s.state()['unlocked']>=1
    press(s,'b tab b')
    log(s,'nanhui')
    s.travel(1)
    log(s,'zhejiang')
    menu(s,1);s.press('a');done(s)
    s.tap_to_phase('a',7)
    menu(s,1);s.press('a')
    assert log(s,'replace')['slot']==dict(region=1,day=0,score=0,count=0)
    press(s,'b b b a ret')
    assert log(s,'first-day')['day']==1

if __name__=='__main__':
    out=Path(sys.argv[1]).resolve()
    out.mkdir(parents=True,exist_ok=False)
    results={}
    print(subprocess.check_output(['qemu-system-arm','--version'],text=True).splitlines()[0])
    for fn in (slot,confirmed,monitor,dusk,across):
        if len(sys.argv)>2 and fn.__name__ not in sys.argv[2:]:continue
        try:
            with tempfile.TemporaryDirectory() as d:
                ram=Path(d)/'test.ram'
                with Session(out/fn.__name__,ram) as s:fn(s,ram)
                if fn in (slot,confirmed):
                    with Session(out/(fn.__name__+'-reload'),ram) as s:
                        title_load(s);s.press('a');done(s);s.tap_to_phase('a',1)
                        assert log(s,fn.__name__+'-cold')['record_count']==1
        except Exception as ex:
            results[fn.__name__+'_error']=str(ex)[:350]
            traceback.print_exc()
        (out/'checks.json').write_text(json.dumps(results,indent=2))
    if any(k.endswith('_error') for k in results):sys.exit(1)
