#!/usr/bin/env python3
"""G11: visit all twelve guides and complete the atlas through player-accessible controls."""
import hashlib
import json
import shutil
import time
from PIL import Image
from qemu_session import ROOT, Session


def capture(s, out, name):
    Image.open(s.screenshot(name+'.ppm')).save(out/(name+'.png'))


def choose(s, slot):
    for field,key,target in [('habitat','right',slot//3),('selection','down',slot%3)]:
        for _ in range(6):
            if s.state()[field]==target: break
            s.key(key,120)
            time.sleep(.27)
        else: raise RuntimeError(('Cannot select',slot,field,s.state()))


def main():
    out=ROOT/'tests/journey'
    out.mkdir(exist_ok=True)
    raw=ROOT/'build/journey-session'
    wanted=[set(range(9)),{0,4,8,6},{0,4,5,6,8},{0,4,8},{0,4,5,6},{0,1,2,3,6},
            {0,2,4,6},{0,2,3,4,6},{0,2,4,5,6,8},{0,3,5,6},{0,2,3,4,6},{0,2,3,4,5,6}]
    log=[]
    with Session(raw) as s:
        s.until(lambda:s.stats().get('phase')==0)
        s.tap_to_phase('ret',7)
        for region,slots_to_record in enumerate(wanted):
            if region:s.travel(region)
            time.sleep(.35)
            capture(s,out,'map-'+str(region+1))
            days=[[slot for slot in group if slot in slots_to_record]
                  for group in [[0,4,8],[6,1,3,7],[2,5]]]
            s.tap_to_phase('z',8)
            assert s.state()['region']==region,s.state()
            time.sleep(.3)
            capture(s,out,'guide-'+str(region+1))
            s.tap_to_phase('ret',1)
            for day,slots in enumerate(days,1):
                if day>1:
                    s.key('x',130)
                    s.until(lambda:s.state()['day']==day)
                    time.sleep(.2)
                for slot in slots:
                    choose(s,slot)
                    boss=region%3==2 and slot==[5,2,8,5][region//3]
                    s.observe(gold=boss,flying=boss and region==11)
            state=s.state()
            log.append({k:state[k] for k in ('region','map_book','cleared_mask','unlocked','atlas_seen','boss_mask','badges','assist')})
            assert state['cleared_mask']==(2<<region)-1 and state['unlocked']==min(region+1,11),state
            print(f"Stop {region+1}: {state['atlas_seen'].bit_count()} species",flush=True)
            if state['phase']==2: s.tap_to_phase('x',7)
            else:
                s.tap_to_phase('shift_r',3)
                s.tap_to_phase('x',7)
        s.tap_to_phase('shift_r',3)
        assert s.state()['atlas_seen']==(1<<30)-1 and not s.state()['assist'] and not s.stats()['fault'],s.state()
        for page in range(5):
            if page:
                s.key('right',140)
                s.until(lambda:s.state()['atlas_page']==page)
            time.sleep(.3)
            capture(s,out,'atlas-'+str(page+1))
    shutil.copyfile(raw/'events.json',out/'events.json')
    (out/'summary.json').write_text(json.dumps({'id':'G11','status':'PASS','stops':log,
        'method':'QEMU keyboard input and read-only guest state','sha256_rom':hashlib.sha256(
        (ROOT/'build/feather.gba').read_bytes()).hexdigest()},indent=2)+'\n')
    print('PASS G11: twelve maps, four bosses, 30 unique birds in one atlas.')


if __name__=='__main__':
    main()
