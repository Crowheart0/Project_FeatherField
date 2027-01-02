#!/usr/bin/env python3
"""G10: collect all nine birds using only real QEMU keyboard events; no video."""
import datetime, hashlib, json, time
from PIL import Image
from qemu_session import Session, ROOT

def main(out=None):
    out=out or ROOT/'tests/collection';out.mkdir(parents=True,exist_ok=True)
    observations=[];seen=0;selection=0
    with Session(out) as s:
        s.until(lambda:s.stats().get('phase')==0 and s.stats()['ins']>100000)
        Image.open(s.screenshot('title.ppm')).save(out/'title.png')
        s.start_field();s.until(lambda:s.stats().get('phase')==1)
        for day,route in enumerate([[0,4,8],[6,1,3,7],[2,5]],1):
            if day>1:
                s.key('x');s.until(lambda:s.stats().get('day')==day)
            for bird in route:
                habitat=bird//3;target=bird%3
                while s.stats()['habitat']!=habitat:
                    previous=s.stats()['habitat'];s.key('right')
                    s.until(lambda:s.stats().get('habitat')!=previous)
                while selection!=target:
                    s.key('down');time.sleep(.45);selection=(selection+1)%3
                time.sleep(.3)
                Image.open(s.screenshot(f'bird-{bird}.ppm')).save(out/f'bird-{bird}.png')
                seen|=1<<bird
                shot=s.observe(gold=bird==[4,3,2][day-1])
                s.until(lambda:s.stats().get('seen')==seen or s.stats().get('fault',0)!=0)
                state=s.stats();assert state['fault']==0,state
                observations.append({'bird_id':bird,'stamps':shot['stamps'],'state':state})
                print(f'Observed bird {bird}: day={day}, seen={state["seen"]}, energy={state["energy"]}',flush=True)
            assert s.stats()['energy']==[1,0,1][day-1],s.stats()
            assert s.state()['stamps']==(1<<day)-1,s.state()
            if day<3:
                s.key('shift_r',160)
                s.until(lambda:s.state()['phase']==3)
                time.sleep(.25)
                Image.open(s.screenshot(f'guide-day{day}.ppm')).save(out/f'guide-day{day}.png')
                s.key('shift_r',160)
                s.until(lambda:s.state()['phase']==1)
        s.until(lambda:s.stats().get('phase')==2)
        final=s.stats()
        final['stamps']=s.state()['stamps']
        assert final['seen']==511 and final['score']==76 and final['phase']==2 and not final['fault'],final
        assert not s.state()['assist'] and s.state()['region_seen_0']==511
        Image.open(s.screenshot('complete.ppm')).save(out/'complete.png')
    summary={'id':'G10','status':'PASS','checked_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
             'method':'real PL050 keyboard events; no direct guest-memory writes','observations':observations,
             'final':final,'sha256':{n:hashlib.sha256((ROOT/n).read_bytes()).hexdigest()
                                    for n in ['build/feather.gba','build/kernel.elf','build/music.pcm']}}
    (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print('PASS G10: nine birds, 76 points, three daily stamps, energy 1/0/1')

    return final
if __name__=='__main__':main()
