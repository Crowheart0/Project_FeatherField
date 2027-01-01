import time,json,tempfile,math,wave,array,statistics,subprocess,os
from pathlib import Path
from contextlib import contextmanager
from device_audit import ready,capture,fresh_stats
from upgrade_cases import title_load,import_slot
from fieldbook_cases import menu,done,dock
from qemu_session import Session
from qa.disk import disk,report

def book(s):
    s.tap_to_phase('tab',3);s.tap_to_phase('b',7);s.tap_to_phase('a',8)
    for _ in range(5):s.press('a')
    time.sleep(.3)

def q6(out):
    with Session(out) as s:
        ready(s);s.start_field();s.observe();book(s)
        capture(s,'offer');s.tap_to_phase('tab',1);report(s);capture(s,'appointment')
        assert s.state()['reminder']==2
        s.tap_to_phase('b',3);s.tap_to_phase('tab',1);s.press('b')
        st=s.state();capture(s,'noon')
        assert (st['time'],st['habitat'],st['selection'])==(1,0,1)
        assert 'TEST GUIDE-04 PASS' in s.log()
    return dict(summary='南汇补位白头鹎，预约槽 2，正午自动选中。空名单保护由同次启动 GUIDE-04 检查')

def q7(out):
    with tempfile.TemporaryDirectory() as tmp:
        p=Path(tmp)/'lead.ram'
        with Session(out/'set',p) as s:
            ready(s);s.start_field();s.observe();book(s);s.tap_to_phase('tab',1)
            menu(s,1);s.press('a');done(s)
        obs={}
        for mode in ['early','noon','late','cancel','travel']:
            with Session(out/mode,p) as s:
                title_load(s);s.press('a');done(s);s.tap_to_phase('a',1)
                assert s.state()['reminder']==2
                if mode=='early':s.press('down');s.observe()
                if mode=='noon':s.press('b');s.observe()
                if mode=='late':s.press('b');s.press('b')
                if mode=='cancel':report(s);s.press('a')
                if mode=='travel':
                    s.tap_to_phase('tab',3);s.tap_to_phase('b',7)
                    for k in ['up','up','down','down','left','right','left','right','a','a','b','b']:s.press(k)
                    if s.state()['assist']:s.travel(1)
                st=s.state();obs[mode]=[st[k] for k in ('reminder','friends_0','time','map_book')]
        assert obs['early'][:2]==[0,1] and obs['noon'][:2]==[0,5] and not obs['cancel'][0]
        ok=not obs['late'][0] and obs['travel'][3]==1 and obs['travel'][0]==2
        return dict(_status='PASS' if ok else 'FAIL',summary='预约、准时、提前、取消、跨站、读档及过期检查 '+str(obs),observations=obs)

def rms(w,a,b):
    w.setpos(round(a*44100));sample=array.array('h',w.readframes(int((b-a)*44100)))
    assert len(sample)>1000
    return round(math.sqrt(sum(x*x for x in sample)/len(sample)),2)

def q15(out):
    data=[]
    with Session(out) as s:
        ready(s);s.start_field();s.tap_to_phase('tab',3);s.tap_to_phase('up',23)
        s.press('down');s.press('a');s.tap_to_phase('b',3);s.tap_to_phase('tab',1)
        assert s.state()['trail_mode'];s.key('p',90);s.until(lambda:s.state()['audio_off']==1)
        for i,want in enumerate([0,6,48,300,300,300]):
            if i==4:s.key('m',90);s.until(lambda:s.state()['audio_off']==3)
            s.until(lambda:not s.state()['flock_ticks']);s.key('a',65)
            s.until(lambda:s.state()['phase']==16)
            st=s.state();time.sleep(.2)
            a=s.audio_time();fx=s.stats()['effects']
            s.until(lambda:s.state()['encounter_ticks']>=want,timeout=40)
            b=s.audio_time();capture(s,'trail'+str(i))
            data.append([want,st['bird_x']-st['camera_x'],s.state()['encounter_ticks'],a,b,s.stats()['effects']-fx])
            s.tap_to_phase('b',1)
    with wave.open(str(out/'audio.wav')) as w:
        vals=[rms(w,a+.35,b) for _,_,_,a,b,_ in data[-3:]]
    assert vals[0]>0 and vals[1:]==[0,0]
    return dict(summary='循声在四个等待区间举镜，长等待有声与静音 RMS '+str(vals),trials=data,rms=vals)

def port(s):
    ready(s);s.press('up');s.tap_to_phase('a',10);s.tap_to_phase('a',7)
    dock(s);s.tap_to_phase('a',14)

def sail(s):
    port(s);s.tap_to_phase('a',7);s.tap_to_phase('a',8);s.tap_to_phase('ret',15)

def q28(out):
    with tempfile.TemporaryDirectory() as tmp:
        path=Path(tmp)/'team.ram';disk(path,[(0x53d805fd,4095,4095)])
        from repair_cases import album_disk
        album_disk(path)
        with Session(out,path) as s:
            data=[]
            def check(name,t):
                st=fresh_stats(s)
                data.append((name,st['track'],st['switches'],st['trackpos']))
                assert st['track']==t and st['playing'],data
            ready(s);check('title',0);title_load(s);check('load',0);s.tap_to_phase('b',0)
            check('back',0);s.press('down');s.tap_to_phase('a',18);s.tap_to_phase('a',17);check('about',0)
            s.tap_to_phase('b',0);s.press('up');s.tap_to_phase('a',13);s.until(lambda:s.state()['menu_screen']==2)
            import_slot(s,0);check('land',1)
            s.tap_to_phase('esc',13);check('pause',1)
            for _ in range(3):s.press('down')
            s.tap_to_phase('a',11);check('outfit',1);s.tap_to_phase('b',13);s.press('down')
            s.tap_to_phase('a',19);check('gifts',1);s.tap_to_phase('b',13);s.tap_to_phase('b',7)
            dock(s);s.tap_to_phase('a',14);check('port',5);s.tap_to_phase('tab',24);check('team',5)
            s.tap_to_phase('b',14);check('port2',5)
            for a,b in zip(data,data[1:]):
                if a[1]==b[1]:assert a[2]==b[2] and b[3]!=a[3],data
        return dict(summary='标题、读档、关于、暂停、换装、礼物、码头及组队的曲号与曲位均正确',samples=data)

def q29(out):
    with Session(out) as s:
        ready(s);s.tap_to_phase('ret',7);obs={}
        for key,name in [('p','MUSIC'),('m','SOUND EFFECTS'),('f5','SNAPSHOT SAVED'),('f9','SNAPSHOT RESTORED'),('f10','MONITOR')]:
            event='EVENT '+name
            for held in (True,False):
                start=s.log().count(event)
                for _ in range(3):
                    s.set_keys({key},True);time.sleep(.11)
                    if not held:s.set_keys({key},False);time.sleep(.1)
                s.set_keys({key},False);time.sleep(.18)
                count=s.log().count(event)-start
                obs[key+str(held)]=count
                assert count==(1 if held else 3),obs
        x=s.state()['map_x'];s.set_keys({'right'},True);time.sleep(1.2);s.set_keys({'right'},False)
        s.until(lambda:not s.stats()['kmask'])
        dx=s.state()['map_x']-x
        return dict(_status='PASS' if dx>1 else 'FAIL',summary=f'五个热键均为长按一次、分按三次，地图长按右键移动 {dx} 格',counts=obs)

def snap(s,restore=False):
    name='EVENT SNAPSHOT '+('RESTORED' if restore else 'SAVED')
    old=s.log().count(name);s.key('f9' if restore else 'f5',55)
    s.until(lambda:s.log().count(name)>old)
    return s.state()

def q32(out):
    trials=[]
    for j,wait in enumerate([.2,2,20]):
        with Session(out/str(j)) as s:
            sail(s)
            for day in range(1,4):
                for _ in range(42):
                    if s.state()['sea_count']:break
                    s.key('a',65);time.sleep(.15)
                assert s.state()['sea_count']
                target=[[419,599,855],[420,600,899],[419,600,855]][j][day-1]
                while True:
                    state=s.state()
                    if state['sea_clock']>=target-3:break
                    assert state['sea_day']==day and state['phase']==15
                    time.sleep(.003)
                saved=snap(s)
                time.sleep(wait)
                resumed=snap(s,True)
                gap=resumed['sea_clock']-saved['sea_clock']
                trials.append([target,wait,saved['sea_clock'],resumed['sea_clock'],resumed['sea_day']])
                assert abs(gap)<=18 and resumed['sea_day']==saved['sea_day'] and resumed['gift_ping']==saved['gift_ping'],trials
                time.sleep(.36)
                if s.state()['phase']==15 and s.state()['sea_day']==day:s.press('b')
            s.until(lambda:s.state()['phase']==2);st=s.state()
            assert st['productive_legs']==3 and st['sea_gift'] and st['gift_ping']==1 and st['event_points']==6,st['event_points']
    return dict(summary='三种等待时间跨三个航段，快照、事件、有效段及船铃次数核对',samples=trials)

def q33(out):
    scores=[]
    def cycle(s,fields,action):
        time.sleep(.22)
        st=snap(s);time.sleep(.15)
        for _ in range(2):
            action();new=snap(s,True);time.sleep(.16)
            assert all(st[k]==new[k] for k in fields),[(k,st[k],new[k]) for k in fields]
            scores.append([new[k] for k in fields])
    with Session(out/'land') as s:
        ready(s);s.start_field();s.tap_to_phase('ret',22)
        cycle(s,['phase','restart_return','record_count'],lambda:s.tap_to_phase('b',1))
        s.tap_to_phase('b',1);s.press('down')
        if s.start_watch()==6:s.frame_bird()
        cycle(s,['phase','focus_stage','record_count'],lambda:s.tap_to_phase('b',1))
        s.tap_to_phase('b',1);s.press('up');s.observe()
        cycle(s,['record_count','badges','badge_ping'],lambda:s.press('down'))
    with Session(out/'gift') as s:
        ready(s);s.press('down');s.press('down');s.tap_to_phase('a',18)
        cycle(s,['phase','about_gift','gift_ping'],lambda:s.tap_to_phase('a',17))
    with tempfile.TemporaryDirectory() as d:
        from repair_cases import album_disk
        p=Path(d)/'team.ram';album_disk(p)
        with Session(out/'team',p) as s:
            title_load(s);import_slot(s,0);dock(s);s.tap_to_phase('a',14);s.tap_to_phase('tab',24)
            cycle(s,['phase','squad','squad_draft','crew_cursor'],lambda:s.press('down'))
            assert 'TEST DMA-09 PASS' in s.log()
    return dict(_status='PARTIAL',summary='五种界面分别恢复两次。同步 DMA 无法在指令中途接收 F5，未声称覆盖中途抢占。',checks=scores)

def q36(out):
    with Session(out) as s:
        ready(s);s.start_field();s.observe()
        menu(s,1);s.press('a');done(s);s.tap_to_phase('a',1)
        start=s.audio_time();lat=[]
        for key in ['right','left','down','up']*8:
            before=s.state()['render_seq']
            t=time.monotonic();s.set_keys({key},True);time.sleep(.04);s.set_keys({key},False)
            s.until(lambda:s.state()['render_seq']!=before and not s.state()['render_busy'])
            lat.append(round((time.monotonic()-t)*1000,1))
        s.tap_to_phase('esc',13)
        for _ in range(4):s.press('down')
        s.tap_to_phase('a',19);s.tap_to_phase('b',13)
        s.until(lambda:not any(s.stats()[k] for k in ('kmask','iq','kq')))
        end=s.audio_time()
        assert s.stats()['fault']==0
    with wave.open(str(out/'audio.wav')) as w:
        windows=[rms(w,start+i*.2,start+i*.2+.2) for i in range(int((end-start)*5))]
    assert min(windows)>0
    return dict(_status='PARTIAL',summary='记录按键至画面提交延迟，未保证奖章与礼物在同一队列满载时触发',median=statistics.median(lat),p95=sorted(lat)[30],maximum=max(lat),minimum_rms=min(windows),ms=lat)

def q30(out):
    from qa.window import focus
    return focus(out)

def q37(out):
    from qa.window import frames
    return frames(out)
