#!/usr/bin/env python3
"""Unified tests: all core assertions and device interactions run in ARM QEMU."""
import argparse, array, datetime, json, math, sys, time, wave
from qemu_session import Session, ROOT
CORE=['CPU-01','CPU-02','CPU-03','CPU-04','CPU-05','CPU-06','CPU-07','CPU-08','BUS-01','BUS-02','BUS-03','DMA-01','DMA-02','DMA-03','SCHED-01','QUEUE-01','SNAP-01','SNAP-02','GAME-01']
HARDWARE=['BOOT-01','GBA-01','GBA-02','INPUT-01','INPUT-02','AUDIO-01','SNAP-03','AUDIO-02','DISPLAY-01',
          'STRATEGY-01','FOCUS-01','FOCUS-02','FOCUS-03','FOCUS-04','HAPPY-01','TRACK-01','ASSIGN-01','FLIGHT-01','MAP-01','ASSIST-01','REGION-AUDIO-01']
def test_field_assignment(s, out, record):
    """Use real PS/2 input and a mid-tracking snapshot for a day-one egret."""
    from PIL import Image
    s.start_field()
    s.key('right',160)
    s.until(lambda:s.state()['habitat']==1)
    s.key('down',160)
    s.until(lambda:s.state()['selection']==1)
    time.sleep(.25)
    Image.open(s.screenshot('assignment.ppm')).save(out/'assignment.png')
    s.start_watch(wanted=4)
    lo,hi=s.focus_target(s.state())
    s.until(lambda:lo+2<=s.state()['focus_pos']<hi-2)
    s.key('z',90)
    s.until(lambda:s.state()['focus_stage']==1 and 0<s.state()['follow_left']<84)
    tracking=s.state()
    Image.open(s.screenshot('tracking.ppm')).save(out/'tracking.png')
    saves=s.log().count('EVENT SNAPSHOT SAVED')
    s.key('f5',100)
    s.until(lambda:s.log().count('EVENT SNAPSHOT SAVED')>saves)
    s.until(lambda:s.state()['phase']==1)
    escaped=s.state()
    restores=s.log().count('EVENT SNAPSHOT RESTORED')
    s.key('f9',100)
    s.until(lambda:s.log().count('EVENT SNAPSHOT RESTORED')>restores)
    restored=s.state()
    shot=s.lock_focus(gold=True)
    record('TRACK-01',tracking['energy']==9 and tracking['seen']==0 and tracking['location']==0
           and escaped['energy']==8 and escaped['score']==escaped['seen']==escaped['alert']==0
           and restored['focus_stage']==1 and 0<restored['follow_left']<=tracking['follow_left']
           and shot['phase']==1 and shot['energy']==6 and shot['seen']==16,
           'first lock is free, running out of time costs one, restore and finish the second exposure',
           f"track_left={tracking['follow_left']}, escaped_energy={escaped['energy']}, restored_left={restored['follow_left']}, success_energy={shot['energy']}")
    s.key('z',100)
    s.until(lambda:s.state()['message']==2)
    duplicate=s.state()
    record('ASSIGN-01',shot['stamps']==1 and shot['score']==8 and duplicate['stamps']==1
           and duplicate['energy']==6 and duplicate['observations']==1 and duplicate['score']==8,
           'clean gold shutter on the assigned egret earns one stamp, duplicate observation earns none',
           f"stamps={duplicate['stamps']}, score={duplicate['score']}, seen={duplicate['seen']}")
def test_map(s,out,record):
    from PIL import Image
    s.tap_to_phase('ret',7)
    entry=s.state()
    s.walk('right')
    step=s.state()
    Image.open(s.screenshot('overworld.ppm')).save(out/'overworld.png')
    s.tap_to_phase('z',8)
    npc=s.state()
    Image.open(s.screenshot('birder.ppm')).save(out/'birder.png')
    s.tap_to_phase('z',1)
    s.tap_to_phase('shift_r',3)
    s.key('right',120)
    s.until(lambda:s.state()['atlas_page']==1)
    s.tap_to_phase('x',7)
    back=s.state()
    record('MAP-01',entry['unlocked']==0 and step['map_x']==entry['map_x']+1 and npc['region']==0 and
           back['phase']==7 and back['map_book']==0 and back['atlas_seen']==0,
           'walk to the Shanghai watcher, talk, enter the field, turn an atlas page and return to the map',
           f"player {entry['map_x']},{entry['map_y']} -> {step['map_x']},{step['map_y']}; region {npc['region']}")
    s.tap_to_phase('z',8)
    s.tap_to_phase('z',1)

def test_flight(s,out,record):
    from PIL import Image
    s.start_field()
    s.start_watch(wanted=6)
    s.until(lambda:s.state()['flight_ticks']>=4)
    initial=s.state()
    s.key('z',100)
    s.until(lambda:s.state()['focus_misses']==1)
    missed_tick=s.state()['flight_ticks']
    s.until(lambda:s.state()['flight_ticks']>=missed_tick+4)
    Image.open(s.screenshot('flight-framing.ppm')).save(out/'flight-framing.png')
    time.sleep(.18)
    s.frame_bird()
    s.until(lambda:s.state()['focus_pos']>4)
    held=s.state()
    s.until(lambda:s.state()['bird_x']!=held['bird_x'])
    moving=s.state()
    Image.open(s.screenshot('flight-focus.ppm')).save(out/'flight-focus.png')
    shot=s.lock_focus()
    record('FLIGHT-01',initial['phase']==6 and held['airborne']==1 and
           (moving['camera_x'],moving['camera_y'])==(moving['bird_x'],moving['bird_y']) and
           held['focus_misses']==1 and held['seen']==0 and held['energy']==9 and
           shot['seen']==1 and shot['score']==6 and shot['energy']==8,
           'move the frame, lock a moving bird, then use the focus meter and record once',
           f"framed at {held['camera_x']},{held['camera_y']}; score={shot['score']}, energy={shot['energy']}")
def test_exploration(s,out,record):
    from PIL import Image
    if s.state()['phase']==0:s.tap_to_phase('ret',7)
    elif s.state()['phase']==1:
        s.tap_to_phase('shift_r',3)
        s.tap_to_phase('x',7)
    s.tap_to_phase('ret',9)
    sequence=['up','up','down','down','left','right','left','right','z','z','x','x']
    earned=s.state()['badges']
    for key in sequence:s.press(key)
    enabled=s.state()
    s.tap_to_phase('x',7)
    s.until(lambda:'track' in s.stats())
    switches=s.stats()['switches']
    tracks=[]
    for map_id in [1,3,6,9]:
        s.travel(map_id)
        target=map_id//3
        s.until(lambda:s.stats().get('track')==target)
        tracks.append(s.stats()['track'])
        assert s.stats()['switches']==switches+target
        if map_id==3:
            n=s.log().count('EVENT SNAPSHOT SAVED')
            s.key('f5',100);s.until(lambda:s.log().count('EVENT SNAPSHOT SAVED')>n)
    s.key('p',120);s.until(lambda:s.stats()['playing']==0)
    s.key('f9',120);s.until(lambda:s.stats()['track']==1 and s.state()['map_book']==3)
    s.until(lambda:s.stats()['playing']==0)
    pos=s.stats()['trackpos']
    time.sleep(1.2)
    assert pos==s.stats()['trackpos']
    s.key('p',120);s.until(lambda:s.stats()['playing']==1)
    s.tap_to_phase('ret',9)
    for key in sequence:s.press(key)
    disabled=s.state()
    record('ASSIST-01',enabled['assist']==1 and not disabled['assist'] and disabled['badges']==earned
           and disabled['unlocked']==enabled['unlocked'] and disabled['region']<=disabled['unlocked'],
           'twelve-key code toggles free travel without awarding badges',str(disabled['badges']))
    record('REGION-AUDIO-01',tracks==[0,1,2,3],'four tracks, same-area continuity, muted position frozen after restore',str(tracks))
    Image.open(s.screenshot('badges.ppm')).save(out/'badges.png')

def summarize(out,results):
    (out/'results.json').write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
    lines=['# 实际测试记录','',f'运行时间：{datetime.datetime.now(datetime.timezone.utc).isoformat()}','','由 `python3 scripts/test.py` 生成；设备和核心机制均在自制 ARM 内核中运行。','','| 编号 | 结果 | 预期 | 实际 | 单独运行 |','|---|---|---|---|---|']
    for r in results:
        lines.append('| '+' | '.join(str(r[k]).replace('\n',' ').replace('|','/') for k in ['id','status','expected','actual','command'])+' |')
    (out/'results.md').write_text('\n'.join(lines)+'\n')
    return int(not results or any(r['status']!='PASS' for r in results))
def main():
    p=argparse.ArgumentParser();p.add_argument('--case');p.add_argument('--list',action='store_true');p.add_argument('--output',default='tests/results');a=p.parse_args()
    if a.list:print('\n'.join(CORE+HARDWARE));return 0
    if a.case and a.case not in CORE+HARDWARE:p.error('Unknown case')
    output=a.output if not a.case or a.output!='tests/results' else 'tests/single/'+a.case
    out=(ROOT/output).resolve();out.mkdir(parents=True,exist_ok=True);results=[]
    def record(id,ok,expected,actual):
        if a.case and a.case!=id:return
        results.append(dict(id=id,status='PASS' if ok else 'FAIL',command=f'python3 scripts/test.py --case {id}',expected=expected,actual=actual))
        print(id,results[-1]['status'],actual,flush=True)
    try:
        with Session(out) as s:
            s.until(lambda:'SELFTEST failures=' in s.log())
            for id in CORE:record(id,f'TEST {id} PASS' in s.log(),'kernel self-test assertion passes',next((x for x in s.log().splitlines() if x.startswith(f'TEST {id} ')),'missing'))
            record('BOOT-01','BOOT FeatherOS' in s.log() and 'SELFTEST failures=0' in s.log(),'ARM kernel boots and all self-tests pass','BOOT + SELFTEST failures=0' if 'SELFTEST failures=0' in s.log() else s.log())
            if a.case in CORE or a.case=='BOOT-01':return summarize(out,results)
            s.until(lambda:s.stats().get('phase')==0 and s.stats().get('ins',0)>100000)
            if a.case in (None,'MAP-01'):
                test_map(s,out,record)
                if a.case=='MAP-01':return summarize(out,results)
            if a.case in ('REGION-AUDIO-01','ASSIST-01'):
                test_exploration(s,out,record)
                return summarize(out,results)
            if a.case=='FLIGHT-01':
                test_flight(s,out,record)
                return summarize(out,results)
            if a.case in ('TRACK-01','ASSIGN-01'):
                test_field_assignment(s,out,record)
                return summarize(out,results)
            s.start_field();s.until(lambda:s.stats().get('phase')==1)
            before=s.stats();s.observe();s.until(lambda:s.stats().get('seen',0)>0)
            observed=s.stats();record('GBA-01',observed['score']>0 and observed['fault']==0,'GBA observation changes score and seen mask',str(observed))
            s.key('a',250);time.sleep(1.1)
            record('INPUT-02',s.stats()['score']==observed['score'] and s.stats()['energy']==observed['energy'],'unmapped key leaves game resources unchanged',str(s.stats()))
            s.key('right',500);s.until(lambda:s.stats().get('habitat')==1)
            record('INPUT-01',s.stats()['habitat']==1,'PS/2 right key changes GBA habitat',str(s.stats()))
            s.key('f5');s.until(lambda:'EVENT SNAPSHOT SAVED' in s.log());saved=s.stats()
            s.observe();s.until(lambda:s.stats().get('score',0)>saved['score'])
            s.key('f9');s.until(lambda:'EVENT SNAPSHOT RESTORED' in s.log());s.until(lambda:s.stats().get('score')==saved['score'])
            record('SNAP-03',s.stats()['score']==saved['score'],'save, observe, restore recovers prior score',str(s.stats()))
            active_end=s.audio_time();s.key('p');s.until(lambda:s.stats().get('playing')==0)
            time.sleep(.3);mute_start=s.audio_time()
            paused=s.stats();s.key('left',500);s.until(lambda:s.stats().get('habitat')==0)
            time.sleep(.8);mute_end=s.audio_time();s.key('p');s.until(lambda:s.stats().get('playing')==1)
            time.sleep(.5);resume_start=s.audio_time();time.sleep(.8);resume_end=s.audio_time();pause_progress=s.stats()['ins']>paused['ins']
            path=s.screenshot();data=path.read_bytes()
            from PIL import Image
            Image.open(path).save(out/'screen.png')
            record('DISPLAY-01',data.startswith(b'P6') and len(set(data[-640*480*3:]))>16,'PL110 renders nonuniform 640x480 game image',f'{path.name}: {len(data)} bytes')
            for day in [2,3]:
                s.key('x',300);s.until(lambda:s.stats().get('day')==day)
            s.key('x',300);s.until(lambda:s.stats().get('phase')==2)
            ended=s.stats();s.key('ret',300);s.until(lambda:s.stats().get('phase')==1 and s.stats().get('score')==0)
            record('GBA-02',ended['phase']==2 and s.stats()['day']==1,'three days end in results and Start resets the trip',f'end={ended}; restart={s.stats()}')
            final=s.stats()
            # Additional mechanics use read-only QMP observations and real PS/2 input.
            s.key('right');s.until(lambda:s.state()['habitat']==1)
            browsed=s.state();duck=s.observe()
            s.key('down');s.until(lambda:s.state()['selection']==1);egret=s.observe()
            s.key('right');s.until(lambda:s.state()['habitat']==2)
            s.key('left');s.until(lambda:s.state()['habitat']==1)
            returned=s.state()
            record('STRATEGY-01',browsed['energy']==9 and browsed['location']==0 and duck['energy']==7 and
                   egret['energy']==4 and returned['alert']==2 and returned['energy']==4,
                   'browsing is free; travel costs 1; repeated observation costs 1 extra; browsing does not reset alert',str(returned))
            s.key('ret');s.until(lambda:s.state()['phase']==1 and s.state()['seen']==0)
            s.start_watch(1500,wanted=4);first=s.state()
            time.sleep(.8);held=s.state();bar_counts=[]
            for _ in range(4):
                frame=Image.open(s.screenshot('focus.ppm')).convert('RGB')
                ink=frame.getpixel((82,92))
                bar_counts.append(sum(count for count,color in frame.crop((112,340,528,364)).getcolors(10000) if color==ink))
                time.sleep(.07)
            frame.save(out/'focus.png');time.sleep(.8)
            record('FOCUS-01',held['phase']==4 and held['focus_ticks']>first['focus_ticks'] and
                   held['focus_misses']==0 and held['seen']==0 and held['energy']==9 and min(bar_counts)>5000,
                   'meter animates and stays visible; holding the entry key does not record or consume attempts',
                   f'{held}; dark_bar_pixels={bar_counts}')
            s.key('x',100);s.until(lambda:s.state()['phase']==1);cancelled=s.state()
            s.start_watch(wanted=4);time.sleep(.18)
            for attempt in range(1,4):
                s.until(lambda:s.state()['focus_pos']<5 or s.state()['focus_pos']>57)
                s.key('z',80);s.until(lambda:s.state()['focus_misses']==attempt);time.sleep(.12)
            failed=s.state()
            s.start_watch(wanted=4);time.sleep(.18)
            s.key('z',80);s.until(lambda:s.state()['focus_misses']==1);time.sleep(.12)
            s.key('x',100);s.until(lambda:s.state()['phase']==1);penalized=s.state()
            record('FOCUS-02',cancelled['energy']==9 and failed['energy']==8 and failed['phase']==1 and
                   failed['seen']==0 and failed['location']==0 and penalized['energy']==7,
                   'free clean cancel; three misses cost exactly 1; cancel after miss also costs 1',str(penalized))
            s.key('ret');s.until(lambda:s.state()['energy']==9)
            s.start_watch(wanted=4);time.sleep(.18)
            saves=s.log().count('EVENT SNAPSHOT SAVED');s.key('f5',100)
            s.until(lambda:s.log().count('EVENT SNAPSHOT SAVED')>saves);time.sleep(.15)
            s.until(lambda:s.state()['focus_pos']<5 or s.state()['focus_pos']>57)
            s.key('z',80);s.until(lambda:s.state()['focus_misses']==1);time.sleep(.12)
            loads=s.log().count('EVENT SNAPSHOT RESTORED');s.key('f9',100)
            s.until(lambda:s.log().count('EVENT SNAPSHOT RESTORED')>loads)
            restored=s.state();completed=s.lock_focus()
            record('FOCUS-03',restored['phase']==4 and restored['focus_misses']==0 and restored['energy']==9 and
                   completed['seen']==1 and completed['energy']==8,
                   'snapshot restores an in-progress focus attempt; it remains playable',str(completed))
            s.key('ret');s.until(lambda:s.state()['phase']==1 and s.state()['seen']==0)
            s.start_watch(wanted=4);s.until(lambda:0<s.state()['focus_pos']<6)
            time.sleep(.1);far=Image.open(s.screenshot('blur-far.ppm')).convert('RGB');far.save(out/'blur-far.png')
            lo,hi=s.focus_target(s.state())
            s.until(lambda:lo+3<=s.state()['focus_pos']<hi-3)
            time.sleep(.08);sharp=Image.open(s.screenshot('blur-sharp.ppm')).convert('RGB');sharp.save(out/'blur-sharp.png')
            from PIL import ImageChops,ImageStat
            region=(328,170,476,270)
            difference=sum(ImageStat.Stat(ImageChops.difference(far.crop(region),sharp.crop(region))).sum)
            panel_same=far.crop((90,174,270,240)).tobytes()==sharp.crop((90,174,270,240)).tobytes()
            record('FOCUS-04',difference>20000 and panel_same and s.state()['seen']==0,
                   'bird becomes sharper near green while cost panel remains unchanged; no automatic recording',
                   f'bird_pixel_difference={difference}, panel_unchanged={panel_same}')
            s.until(lambda:lo+2<=s.state()['focus_pos']<hi-2);s.key('z',80)
            s.until(lambda:s.state()['phase']==5 and s.state()['focus_ticks']>0)
            success=s.state();Image.open(s.screenshot('happy.ppm')).save(out/'happy.png')
            saves=s.log().count('EVENT SNAPSHOT SAVED');s.key('f5',100)
            s.until(lambda:s.log().count('EVENT SNAPSHOT SAVED')>saves)
            s.key('z',80);time.sleep(.1);s.key('x',80)
            s.until(lambda:s.state()['phase']==1);finished=s.state()
            loads=s.log().count('EVENT SNAPSHOT RESTORED');s.key('f9',100)
            s.until(lambda:s.log().count('EVENT SNAPSHOT RESTORED')>loads)
            replay=s.state();s.until(lambda:s.state()['phase']==1);after=s.state()
            record('HAPPY-01',success['score']==6 and success['energy']==8 and success['seen']==1 and
                   finished['score']==6 and finished['energy']==8 and finished['day']==1 and replay['phase']==5 and
                   after['score']==6 and after['energy']==8 and after['seen']==1,
                   'success animates once; extra keys do not charge or advance day; snapshot resumes happy animation',str(after))
            test_field_assignment(s,out,record)
            test_flight(s,out,record)
            test_exploration(s,out,record)
        with wave.open(str(out/'audio.wav')) as w:raw=w.readframes(w.getnframes());rate=w.getframerate();channels=w.getnchannels()
        pcm=array.array('h',raw)
        def rms_between(start,end):
            window=pcm[int(start*rate*channels):int(end*rate*channels)]
            return math.sqrt(sum(x*x for x in window)/max(1,len(window)))
        blocks=[rms_between(t/10,(t+2)/10) for t in range(5,int(active_end*10)-2,2)]
        quiet=rms_between(mute_start+.1,mute_end-.1);resumed=rms_between(resume_start,resume_end)
        record('AUDIO-02',pause_progress and mute_end-mute_start>.3 and quiet<5 and resumed>100,'pause produces silence, resume produces sound, game keeps executing',f'mute_rms={quiet:.2f}, resumed_rms={resumed:.1f}, game_progress={pause_progress}')
        record('AUDIO-01',bool(blocks) and min(blocks)>100 and final['audio']>before['audio'] and final['ins']>before['ins'],'every 200ms active audio window is non-silent during game input',f'minimum_window_rms={min(blocks):.1f}, windows={len(blocks)}, rate={rate}, channels={channels}, audio_delta={final["audio"]-before["audio"]}')
    except Exception as e:record(a.case or 'HARNESS',False,'QEMU test workflow completes',str(e))
    return summarize(out,results)
if __name__=='__main__':sys.exit(main())
