"""Q26: drive a whole unassisted walk with PL050 input, through a cold restart."""
import json, subprocess, tempfile, time
from pathlib import Path
from qemu_session import ROOT, Session
from device_audit import ready, capture
from fieldbook_cases import menu,done
from upgrade_cases import title_load

def route_data(folder):
    src=folder/'plan.c'
    src.write_text('''#include "rules.h"
#include <stdio.h>
int main(void){
 for(unsigned m=0;m<12;m++){
  printf("%u %u %u ",campaign_goal(m),campaign_boss_slot(m),world_exit_y(m));
  for(int i=0;i<9;i++)printf("%u ",birds[region_species(m,i)].preferred);
  for(int i=0;i<96;i++)printf("%u ",!!world_walkable(m,i%16,i/16));
  for(int i=0;i<9;i++)for(int t=0;t<3;t++)for(int k=0;k<2;k++){
    GameState g;rules_init(&g);g.region=m;g.habitat=i/3;g.selection=i%3;g.day=t+1;g.time=t;g.focus_stage=k;
    printf("%u ",rules_gold_start(&g));
  }
  puts("");
 }
}''')
    subprocess.run(['gcc','-O2','-Isrc/game',str(src),'src/game/rules.c','-o',str(folder/'plan')],cwd=ROOT,check=True)
    return [list(map(int,line.split())) for line in subprocess.check_output([str(folder/'plan')],text=True).splitlines()]

def steps(st,row):
    start=st['map_x']+16*st['map_y']
    end=14+row[2]*16
    queue=[start];path={start:[]}
    for pos in queue:
        if pos==end:return path[pos]
        for d,key in [(1,'right'),(-1,'left'),(16,'down'),(-16,'up')]:
            p=pos+d
            if p not in path and 0<=p<96 and p%16 and row[12+p]:
                queue.append(p);path[p]=path[pos]+[key]
    raise AssertionError('no legal exit')

def tap(s,k):
    start=s.state()['input_count']
    s.set_keys({k},True)
    time.sleep(.065)
    s.set_keys({k},False)
    s.until(lambda:s.state()['input_count']!=start,timeout=5)
    time.sleep(.055)

def photograph(s,slot,hour,boss,fly,row):
    for attempt in range(12):
        st=s.state()
        if st['day']>hour+1 or st['energy']<5 or st['seen']&(1<<slot):
            s.tap_to_phase('ret',22);s.tap_to_phase('a',1)
        for _ in range(hour+1-s.state()['day']):tap(s,'b')
        for key,field,want in [('right','habitat',slot//3),('down','selection',slot%3)]:
            for _ in range((want-s.state()[field])%3):tap(s,key)
        try:
            if s.start_watch(140,wanted=6 if fly else None)==6:
                time.sleep(.25);s.frame_bird()
            time.sleep(.2)
            deadline=time.monotonic()+35
            while time.monotonic()<deadline:
                st=s.state()
                if st['phase']!=4:break
                center=row[108+slot*6+hour*2+st['focus_stage']]
                if center<=st['focus_pos']<center+2:
                    s.key('z',80)
                    stage=st['focus_stage'];miss=st['focus_misses']
                    s.until(lambda:(lambda q:q['phase']!=4 or q['focus_stage']!=stage or q['focus_misses']!=miss)(s.state()),timeout=2)
                    time.sleep(.12)
                else:time.sleep(.01)
            s.until(lambda:s.state()['phase']==1,timeout=20)
            result=s.state()
            assert result['seen']&(1<<slot)
        except (AssertionError,TimeoutError):
            if s.state()['phase']==5:s.until(lambda:s.state()['phase']==1)
            if s.state()['seen']&(1<<slot) and (not boss or s.state()['boss_mask']&(1<<s.state()['region'])):return
            if s.state()['phase'] in (16,4,6):s.tap_to_phase('b',1)
            if s.state()['phase']!=1:raise
            continue
        if not boss or result['boss_mask']&(1<<result['region']):return
    raise AssertionError(('shutter',slot,hour,s.state()['phase']))

def q26(out):
    with tempfile.TemporaryDirectory() as temp:
        path=Path(temp)/'walk.ram'
        data=route_data(Path(temp))
        history=[]
        log=out/'journey.json'
        for start,end in [(0,6),(6,12)]:
            with Session(out/str(start),path) as s:
                if not start:
                    ready(s);s.tap_to_phase('ret',7)
                else:
                    title_load(s);s.press('a');done(s);s.tap_to_phase('a',7)
                    restored=s.state()
                    assert all(restored[k]==checkpoint[k] for k in checkpoint)
                for m in range(start,end):
                    st=s.state()
                    assert st['map_book']==st['region']==st['unlocked']==m and not st['assist']
                    s.tap_to_phase('a',8);s.tap_to_phase('ret',1)
                    goal,boss=data[m][:2]
                    # Only one copy of each required local slot. Avoid dusk-only
                    # birds except for the mandatory bosses.
                    slots=([boss] if boss!=9 else [])+[0,3,6,1,4,7]
                    for slot in slots[:goal]:
                        photograph(s,slot,data[m][3+slot] if slot==boss else 0,slot==boss,m==11 and slot==boss,data[m])
                    assert s.state()['cleared_mask']==(2<<m)-1
                    s.tap_to_phase('tab',3);s.press('b')
                    if m==11:
                        s.until(lambda:s.state()['phase'] in (7,20));time.sleep(.35)
                        if s.state()['phase']==20:s.press('a')
                    s.until(lambda:s.state()['phase']==7,timeout=18)
                    s.tap_to_phase('a',8)
                    for _ in range(8):tap(s,'a')
                    s.until(lambda:s.state()['phase']==18)
                    s.tap_to_phase('a',7);s.tap_to_phase('a',8)
                    for _ in range(7):tap(s,'a')
                    s.until(lambda:s.state()['phase']==1)
                    s.tap_to_phase('tab',3);s.tap_to_phase('b',7)
                    st=s.state()
                    assert st['crew']==st['reward_flags']==(2<<m)-1 and not st['assist']
                    s.until(lambda:s.stats()['track']==(6 if m==11 else 4 if m==6 else 1+m//3))
                    entry={k:st[k] for k in ['map_book','crew','reward_flags','boss_mask','unlocked','cleared_mask','assist','record_count']}
                    entry['track']=s.stats()['track']
                    history.append(entry);log.write_text(json.dumps(history,indent=2))
                    capture(s,f'station-{m}')
                    for key in steps(st,data[m]):s.walk(key)
                if not start:
                    st=s.state()
                    checkpoint={k:st[k] for k in ['map_book','reward_flags','crew','record_count','atlas_seen','boss_mask','unlocked']}
                    menu(s,1);s.press('a');done(s)
                else:
                    assert s.state()['phase']==21 and s.state()['boss_mask']==0x924
                    s.tap_to_phase('a',14);s.tap_to_phase('a',7);s.tap_to_phase('a',8);s.tap_to_phase('ret',15)
                    for day in (1,2,3):
                        endtime=time.monotonic()+14
                        while time.monotonic()<endtime:
                            st=s.state()
                            if st['sea_count'] or st['sea_day']!=day:break
                            # Give the renderer a chance to finish the last plate.
                            # An early key retry can queue two independent B edges.
                            if any(st[f'flock_{i}_state']==0 and 82*16<=st[f'flock_{i}_x']<=158*16 for i in range(6)):
                                s.key('a',75);time.sleep(.23)
                            else:time.sleep(.045)
                        st=s.state()
                        assert st['sea_count'] and st['sea_day']==day,(day,st['sea_day'],st['sea_count'])
                        s.key('b',100)
                        s.until(lambda:s.state()['sea_day']==day+1,timeout=6)
                        time.sleep(.15)
                    s.until(lambda:s.state()['phase']==2)
                    st=s.state()
                    assert st['productive_legs']==3 and st['sea_gift'] and st['cleared_mask']==8191 and not st['assist']
                    capture(s,'sea')
        return dict(summary='无辅助经键盘走完十二站，四首领、十二份赠礼和签约，重启后出海三段均有记录',stations=history,checkpoint=checkpoint)
