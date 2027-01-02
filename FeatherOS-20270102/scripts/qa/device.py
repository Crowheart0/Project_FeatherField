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
                deadline=time.monotonic()+12
                while time.monotonic()<deadline:
                    st=s.state()
                    if st['sea_count'] or st['sea_day']!=day:break
                    if any(st[f'flock_{i}_state']==0 and 82*16<=st[f'flock_{i}_x']<=158*16 for i in range(6)):
                        s.key('a',75);time.sleep(.24)
                    else:time.sleep(.04)
                st=s.state()
                assert st['sea_count'] and st['sea_day']==day,(day,st['sea_day'],st['sea_count'])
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
                if s.state()['phase']==15 and s.state()['sea_day']==day:
                    s.key('b',100);s.until(lambda:s.state()['sea_day']==day+1,timeout=6)
                    time.sleep(.15)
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
    dma=pressure(out,33)
    return dict(summary='五种界面各恢复两次，另在长 DMA 剩余 63488 单元时保存，恢复两轮并比较图鉴像素',checks=scores,dma=dma)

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
    stress=pressure(out,36)
    return dict(summary='满队列时注入礼物和徽章，联动 F5 与图鉴翻转，16 次共 32 个高优先级音效进入声部，另记录普通按键延迟',stress=stress,median=statistics.median(lat),p95=sorted(lat)[30],maximum=max(lat),minimum_rms=min(windows),ms=lat)

def q30(out):
    from qa.window import focus
    return focus(out)

def q37(out):
    from qa.window import frames
    return frames(out)

def pressure(out,n):
    from run import ROOT
    import sys
    log=out/'pressure.log'
    task='from qa.device import stress_child;stress_child()'
    args=[sys.executable,'-c',task,str(out),str(n)]
    p=subprocess.run(args,cwd=ROOT,env=dict(os.environ,PYTHONPATH=str(ROOT/'scripts')),capture_output=True,text=True,timeout=150)
    log.write_text(p.stdout+p.stderr)
    assert p.returncode==0,(p.stdout+p.stderr)[-1000:]
    return json.loads(p.stdout.splitlines()[-1])

def stress_child():
    """Temporary test-only peripherals. The game ROM and snapshot service are unchanged."""
    import ast,sys
    from unittest.mock import patch
    from run import ROOT,command
    out=Path(sys.argv[1])/'stress'
    n=int(sys.argv[2])
    with tempfile.TemporaryDirectory(prefix='feather-stress-') as tmp:
        d=Path(tmp);elf=str(d/'probe.elf')
        spec=ast.parse((ROOT/'scripts/build.py').read_text())
        src=next(ast.literal_eval(i.value) for i in ast.walk(spec) if isinstance(i,ast.Assign) and getattr(i.targets[0],'id','')=='src')
        main=(ROOT/'src/kernel/main.c').read_text()
        drivers=(ROOT/'src/kernel/drivers.c').read_text()
        if n==33:
            # Reserve one halfword above __bss_end. On an F5 edge enqueue a 65536-unit
            # DMA3 with fixed addresses, then use up one real scheduling quantum.
            sym=subprocess.check_output(['arm-none-eabi-nm',str(ROOT/'build/game.elf')],text=True)
            assert int(next(line.split()[0] for line in sym.splitlines() if line.endswith(' __bss_end')),16)<=0x203ff00
            main=main.replace("if(command=='S') {snapshot_save(&game);",r"""
            if(command=='S') {
                if(!game.dma_remaining){
                    gba_write(&game,0x040000d4,0x02000000,4);
                    gba_write(&game,0x040000d8,0x0203ff00,4);
                    gba_write(&game,0x040000dc,0x81400000,4);
                    gba_run(&game,2048);
                    if(game.dma_remaining==63488)uart_puts("QA MID DMA\n");
                }
                snapshot_save(&game);""")
            main=main.replace('if(restored) resume_game();',r"""
                if(restored){
                    resume_game();
                    if(game.dma_remaining==63488 && game.dma_dst==0x0203ff00 && game.dma_src==0x02000000)
                        uart_puts("QA DMA RESUME\n");
                }""")
            main=main.replace('        frames+=',r"""
        if(!game.dma_remaining && gba_read(&game,0x0203ff00,2)==0x4154){
            uart_puts("QA DMA COMPLETE\n");gba_write(&game,0x0203ff00,0,2);
        }
        frames+=""")
        else:
            drivers+=r"""
void pressure_fx(void){
    for(unsigned i=1;i<=8;i++)audio_fx(0x7f000000u|(i<<8)|FX_PAGE);
    if(fx_queue_len==8)uart_puts("QA QUEUE FULL\n");
    audio_fx(0x7f000900u|FX_GIFT);audio_fx(0x7f000a00u|FX_BADGE);
}
"""
            drivers=drivers.replace('unsigned id=fx_queue[pick];',r"""unsigned id=fx_queue[pick];
            if(id==FX_GIFT)uart_puts("QA VOICE GIFT\n");
            if(id==FX_BADGE)uart_puts("QA VOICE BADGE\n");""")
            main=main.replace("if(command=='S') {snapshot_save(&game);","if(command=='S') {extern void pressure_fx(void);pressure_fx();snapshot_save(&game);")
        for file,source in [('main.c',main),('drivers.c',drivers)]:
            (d/file).write_text(source)
            src[src.index('src/kernel/'+file)]=str(d/file)
        subprocess.run(['arm-none-eabi-gcc','-mcpu=arm926ej-s','-marm','-O2','-std=c99','-ffreestanding','-fno-builtin',
             '-Wall','-Wextra','-Werror','-DGAME_RULES_KERNEL','-Isrc/gba','-Isrc/kernel','-Ibuild','-Isrc/game',
             '-nostdlib','-Wl,-z,noexecstack','-Wl,-T,src/kernel/link.ld',*src,'-lgcc','-o',elf],cwd=ROOT,check=True)
        def launch(**kw):
            args=command(**kw);args[args.index('-kernel')+1]=elf
            return args
        with patch('qemu_session.command',launch), Session(out) as s:
            ready(s);s.tap_to_phase('ret',7)
            if n==33:
                s.tap_to_phase('tab',3);time.sleep(.4)
                image=capture(s,'start').crop((20,36,620,436)).tobytes()
                for i in (1,2):
                    snap(s);s.until(lambda:s.log().count('QA DMA COMPLETE')>=2*i-1,timeout=5)
                    s.press('right');snap(s,True)
                    s.until(lambda:s.log().count('QA DMA COMPLETE')==2*i,timeout=5)
                    time.sleep(.5)
                    assert image==capture(s,f'load{i}').crop((20,36,620,436)).tobytes()
                assert s.log().count('QA MID DMA')==s.log().count('QA DMA RESUME')==2 and not s.stats()['fault']
                result={'remaining':63488,'cycles':2,'completions':4}
            else:
                medians=[];start=s.audio_time()
                for stress in (False,True):
                    times=[]
                    for j in range(16):
                        phase=3 if j%2==0 else 7
                        before=s.state()['render_seq']
                        keys={'f5','tab','f10'} if stress else {'tab'}
                        begin=time.monotonic();s.set_keys(keys,True);time.sleep(.04);s.set_keys(keys,False)
                        s.until(lambda:(lambda st:st['render_seq']!=before and st['phase']==phase and not st['render_busy'])(s.state()))
                        times.append(round((time.monotonic()-begin)*1000,2))
                        if stress:
                            s.until(lambda:s.log().count('QA VOICE GIFT')>=j+1 and s.log().count('QA VOICE BADGE')>=j+1,timeout=4)
                        time.sleep(.20)
                    medians.append(dict(median=statistics.median(times),p95=sorted(times)[math.ceil(.95*len(times))-1],maximum=max(times),ms=times))
                end=s.audio_time()
                s.until(lambda:not any(s.stats()[k] for k in ('kmask','iq','kq')))
                assert not s.stats()['fault'] and s.log().count('QA QUEUE FULL')==16 and s.log().count('EVENT SNAPSHOT SAVED')==16
                result=dict(no_load=medians[0],under_load=medians[1],full=16,voices=32)
        if n==36:
            with wave.open(str(out/'audio.wav')) as w:
                result['minimum_rms']=min(rms(w,start+i*.2,start+i*.2+.2) for i in range(int((end-start)*5)))
            assert result['minimum_rms']>0
        print(json.dumps(result))

