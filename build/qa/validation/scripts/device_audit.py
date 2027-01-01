"""Black-box sessions with real PS/2 edges. QMP only reads guest memory."""
import tempfile
import time
from pathlib import Path
from PIL import Image, ImageChops
from qemu_session import Session

def ready(s):
    s.until(lambda: s.stats().get('ins',0)>100000 and s.stats().get('phase')==0)

def fresh_stats(s):
    t=s.stats()['us']
    s.until(lambda:s.stats().get('us',t)!=t)
    return s.stats()

def capture(s,name):
    with Image.open(s.screenshot(name+'.ppm')) as im:
        im.save(s.folder/(name+'.png'))
        return im.convert('RGB')

def test_switches(out,record):
    with Session(out) as s:
        ready(s)
        s.start_field()
        s.tap_to_phase('esc',13)
        s.key('p',80)
        s.until(lambda:s.stats()['playing']==0)
        first=s.state()['audio_off']
        s.key('m',80)
        s.until(lambda:'EVENT SOUND EFFECTS' in s.log())
        time.sleep(.25)
        both=s.state()['audio_off']
        s.key('p',80)
        s.until(lambda:s.stats()['playing']==1)
        only_fx=s.state()['audio_off']
        muted=fresh_stats(s)
        for _ in range(3):s.press('down')
        mid=fresh_stats(s)
        s.key('m',80)
        s.until(lambda:s.log().count('EVENT SOUND EFFECTS')>=2)
        for _ in range(3):s.press('up')
        end=fresh_stats(s)
        seq=[first,both,only_fx,s.state()['audio_off']]
        record('MIX-01',seq==[1,3,2,0] and end['playing']==1,
               'P/M and menu show the same state',f'audio_off={seq}, playing={end["playing"]}')
        record('MIX-02',muted['effects']==mid['effects']<end['effects'] and
               muted['audio']<mid['audio']<end['audio'] and end['fault']==0,
               'SFX switch suppresses only sound events',
               f'effects={[i["effects"] for i in (muted,mid,end)]}, audio={[i["audio"] for i in (muted,mid,end)]}')

def test_utilities(out,record):
    with Session(out) as s:
        ready(s)
        s.key('f9',80)
        s.until(lambda:'EVENT SNAPSHOT EMPTY' in s.log())
        st=s.state()
        record('SNAP-05',st['phase']==0 and not s.stats()['snapshot'] and not s.stats()['fault'],
               'empty F9 must leave the title playable',f'phase={st["phase"]}, snapshot={s.stats()["snapshot"]}')
        s.start_field()
        def strip(name):
            fresh_stats(s)
            time.sleep(.14)
            return capture(s,name).crop((26,460,610,478))
        before=strip('hud-before')
        s.key('f10',80)
        s.until(lambda:'EVENT MONITOR' in s.log())
        active=strip('hud-on')
        s.key('f10',80)
        s.until(lambda:s.log().count('EVENT MONITOR')==2)
        after=strip('hud-off')
        changes=ImageChops.difference(before,active).getbbox()
        record('HUD-01',bool(changes) and before.tobytes()==after.tobytes() and s.state()['phase']==1,
               'F10 toggles the actual diagnostic strip',f'changed_bbox={changes}, restored={before.tobytes()==after.tobytes()}')
        masks=[]
        for a,b,bit in [('a','z',1),('b','x',2),('tab','shift_r',4),('ret','kp_enter',8)]:
            s.set_keys({a,b},True)
            try:
                s.until(lambda:s.stats()['kmask']==bit,timeout=4)
                s.set_keys({a},False)
                masks.append(fresh_stats(s)['kmask'])
            finally:
                s.set_keys({a,b},False)
            s.until(lambda:s.stats()['kmask']==0)
        record('INPUT-05',masks==[1,2,4,8] and not s.stats()['fault'],
               'one alias remains held when its partner is released',f'held masks={masks}, released={s.stats()["kmask"]}')

if __name__=='__main__':
    with tempfile.TemporaryDirectory() as d:
        for fn in (test_switches,test_utilities):
            fn(Path(d),lambda cid,ok,expected,actual: print(cid,ok,actual,flush=True))

def test_persistence(out,record):
    fields=('habitat','selection','day','score','seen','energy','atlas_seen','region_seen_0')
    def sample(s):return tuple(s.state()[k] for k in fields)
    def choose(s,cmd,slot):
        s.tap_to_phase('esc',13)
        s.until(lambda:s.state()['menu_screen']==0)
        for _ in range(cmd):s.press('down')
        s.press('a')
        s.until(lambda:s.state()['menu_screen']==cmd)
        for _ in range(slot):s.press('down')
        s.press('a')
        s.until(lambda:s.state()['menu_screen']==0 and s.state()['save_request']==0)
        assert s.state()['save_result']==0
        s.tap_to_phase('a',1)
    with tempfile.TemporaryDirectory() as folder:
        ram=Path(folder)/'shared.ram'
        expected={}
        with Session(out/'first',ram) as a:
            ready(a)
            a.start_field()
            a.tap_to_phase('esc',13)
            a.until(lambda:a.state()['menu_screen']==0)
            assert not any(a.state()[f'save_slots_{i}'] for i in range(4))
            a.tap_to_phase('esc',1)
            a.observe()
            a.key('f5',90)
            a.until(lambda:'EVENT SNAPSHOT SAVED' in a.log())
            for slot,key in enumerate((None,'right','x','down')):
                if key:a.press(key)
                expected[slot]=sample(a)
                choose(a,1,slot)
            summary=[a.state()[f'save_slots_{i}'] for i in range(4)]
        with Session(out/'second',ram) as b:
            ready(b)
            assert b.stats()['snapshot']==0
            got={}
            for slot in reversed(range(4)):
                choose(b,2,slot)
                got[slot]=sample(b)
            actual=[b.state()[f'save_slots_{i}'] for i in range(4)]
            ok=expected==got and actual==summary and len(set(got.values()))==4 and all(n>>31 for n in actual)
            record('PERSIST-01',ok and not b.stats()['fault'],'four persistent states',
                   f'saved={expected}, loaded={got}, summary={actual}, snapshot={b.stats()["snapshot"]}')

def test_pages(out,record):
    with Session(out) as s:
        ready(s)
        s.press('down');s.press('down');s.tap_to_phase('a',18)
        assert s.state()['about_gift']==1
        s.tap_to_phase('a',17);s.tap_to_phase('b',0)
        assert s.state()['menu_row']==2
        s.press('a')
        s.until(lambda:s.state()['phase']==17)
        s.tap_to_phase('b',0)
        s.tap_to_phase('esc',13)
        for _ in range(4):s.press('down')
        s.tap_to_phase('a',19)
        st=s.state()
        fresh_stats(s)
        capture(s,'myzornis')
        s.tap_to_phase('b',13)
        record('PAGES-01',st['menu_row']==12 and st['about_gift']==1 and not st['reward_flags']
               and s.state()['menu_row']==4,'cover to case and back',f'gift={st["about_gift"]}, slot={st["menu_row"]}, return=13')

def test_routes(out,record):
    with Session(out) as s:
        ready(s)
        s.press('up');s.tap_to_phase('a',10)
        fresh_stats(s)
        base=capture(s,'route')
        header=base.crop((20,36,620,73)).tobytes()
        rows=[]
        for i in range(16):
            s.press('down' if i<8 else 'up')
            target=i+1 if i<8 else 15-i
            s.until(lambda:s.state()['route_cursor']==target)
            pic=capture(s,'route-'+str(i))
            assert pic.crop((20,36,620,73)).tobytes()==header
            assert pic.crop((20,100,620,350)).tobytes()!=base.crop((20,100,620,350)).tobytes()
            rows.append(target);base=pic
        record('PAGES-02',len(rows)==16 and not s.stats()['fault'],'stable title and changing rows',str(rows))

def test_sea(out,record):
    def signed(x):return x-2**32 if x>=2**31 else x
    with Session(out) as s:
        ready(s)
        s.press('up');s.tap_to_phase('a',10);s.tap_to_phase('a',7)
        s.walk('right',3);s.walk('up',2);s.walk('right',4);s.walk('up')
        s.tap_to_phase('a',14);s.tap_to_phase('a',7)
        assert s.state()['map_book']==12
        s.walk('up');s.press('a')
        assert s.state()['phase']!=1
        if s.state()['phase']!=7:s.tap_to_phase('b',7)
        s.walk('down');s.tap_to_phase('a',8);s.tap_to_phase('ret',15)
        s.until(lambda:s.state()['sea_clock']>5 and s.stats()['track']==5)
        start=s.state()['sea_clock'];t=time.monotonic()
        time.sleep(3)
        dt=time.monotonic()-t;delta=s.state()['sea_clock']-start
        pans=[]
        for key in ('right','left'):
            s.set_keys({key},True)
            try:time.sleep(.5)
            finally:s.set_keys({key},False)
            pans.append(signed(s.state()['sea_pan']))
        capture(s,'sea-watch')
        record('VOYAGE-01',45*dt<delta<75*dt and pans[0]>0 and pans[1]<pans[0]
               and s.state()['sea_day']==1,'clock, track and horizontal pan',
               f'{delta} ticks / {dt:.3f}s, pan={pans}, track={s.stats()["track"]}')
        s.tap_to_phase('esc',13)
        frozen=s.state()['sea_clock'];time.sleep(1.2)
        assert s.state()['sea_clock']==frozen
        s.tap_to_phase('b',15)
        for day in (2,3):
            s.press('b');s.until(lambda:s.state()['sea_day']==day)
        start=time.monotonic()
        s.until(lambda:s.state()['phase']==2,timeout=24)
        elapsed=time.monotonic()-start
        fresh_stats(s)
        capture(s,'sea-results')
        st=s.state()
        record('VOYAGE-02',12<elapsed<22 and not (st['badges']&(1<<16)) and not st['sea_gift'] and not st['productive_legs'] and not s.stats()['fault'],
               'pause, night and results',f'paused={frozen}, night={elapsed:.2f}s, phase={st["phase"]}, badges={st["badges"]}')

def test_loop(out,record):
    from device_cases import _wav_rms_tail
    with Session(out) as s:
        ready(s)
        s.start_field()
        s.until(lambda:s.stats()['track']==1)
        s.key('m',80)
        s.until(lambda:'EVENT SOUND EFFECTS' in s.log())
        st=fresh_stats(s);start=st['switches'];deadline=time.monotonic()+26
        while time.monotonic()<deadline:
            end=fresh_stats(s)
            if end['trackpos']<st['trackpos']:break
            st=end
        else:raise AssertionError('no track wrap')
        time.sleep(.25)
        rms=_wav_rms_tail(s.wav,1.5)
        s.press('right')
        record('LOOP-01',end['switches']==start and st['track']==end['track']==1 and
               st['trackpos']>330000 and end['trackpos']<35000 and rms>100 and s.state()['habitat']==1,
               'wrap without a track change',f'pos={st["trackpos"]}->{end["trackpos"]}, RMS={rms:.1f}, switches={start}')

def test_pick(out,record):
    with Session(out) as s:
        ready(s);s.start_field()
        def view(name):
            fresh_stats(s)
            im=capture(s,name)
            return im.crop((170,85,470,245)),im.crop((25,281,590,305))
        robin,first=view('guest')
        s.press('right');duck,second=view('duck')
        assert s.state()['habitat']==1 and s.state()['selection']==0
        s.press('left');back,last=view('back')
        def change(a,b):
            return sum(x!=y for x,y in zip(a.getdata(),b.getdata()))
        diff=change(robin,duck);reverse=change(duck,back)
        record('PICK-01',min(diff,reverse)>800 and first.tobytes()==last.tobytes()!=second.tobytes()
               and s.state()['score']==s.state()['habitat']==0,'distinct image and restored name',
               f'changed pixels={diff}/{reverse}, score={s.state()["score"]}')

def test_reward(out,record):
    import check_rewards
    result=check_rewards.main(out)
    record('CASE-01',result['flags']==result['pin']==1,'walk, claim and equip',str(result))

def test_fx_wave(out,record):
    from device_cases import _wav_rms_tail
    with Session(out) as s:
        ready(s)
        s.start_field()
        s.tap_to_phase('esc',13)
        s.until(lambda:s.state()['menu_screen']==0)
        s.key('p',80)
        s.until(lambda:s.stats()['playing']==0)
        start=fresh_stats(s)
        quiet=_wav_rms_tail(s.wav,.6)
        for _ in range(3):s.press('down')
        time.sleep(.2)
        effects=_wav_rms_tail(s.wav,1.0)
        assert s.state()['menu_row']==3
        s.key('m',80)
        s.until(lambda:s.state()['audio_off']==3)
        for _ in range(3):s.press('up')
        time.sleep(.3)
        silent=_wav_rms_tail(s.wav,.65)
        end=fresh_stats(s)
        record('MIX-03',quiet<5 and effects>40 and silent<5 and start['trackpos']==end['trackpos']
               and end['playing']==0 and s.state()['menu_row']==0,'isolated SFX in device WAV',
               f'RMS={quiet:.2f}, {effects:.2f}, {silent:.2f}, trackpos={start["trackpos"]}->{end["trackpos"]}')

def test_last_pages(out,record):
    import hashlib
    with Session(out) as s:
        ready(s)
        s.tap_to_phase('ret',7)
        pages={}
        for key,phase,field,count in [('tab',3,'atlas_page',7),('ret',9,'badge_page',5)]:
            s.tap_to_phase(key,phase)
            def read(index):
                st=s.state()
                assert st['phase']==phase and st[field]==index
                s.until(lambda:not s.state()['render_busy'])
                time.sleep(.12)
                im=capture(s,field+'-'+str(index)+'-'+str(s.state()['input_count']))
                return hashlib.sha256(im.crop((20,36,620,436)).tobytes()).hexdigest()
            images=[read(0)]
            for index in range(1,count):
                s.press('right')
                images.append(read(index))
            assert len(set(images))==count
            s.press('right')
            assert read(0)==images[0]
            s.press('left')
            assert read(count-1)==images[-1]
            pages[field]=[h[:9] for h in images]
            s.tap_to_phase('b',7)
        record('PAGES-03',s.state()['phase']==7 and not s.stats()['fault'],
               'all pages distinct and wrap without stale pixels',f'frame hashes={pages}, both wraps identical')

def test_collection(out,record):
    from check_collection import main
    st=main(out)
    record('COLLECT-01',st['seen']==511 and st['stamps']==7 and st['score']==76 and not st['fault'],
           'complete three-day walk',f'days=3, energy=1/0/1, stamps={st["stamps"]}, seen={st["seen"]}, score={st["score"]}, phase={st["phase"]}, fault={st["fault"]}')

def test_mountain(out,record):
    import array,math,sys,wave
    with Session(out) as s:
        ready(s)
        s.press('up');s.tap_to_phase('a',10)
        for _ in range(3):s.press('right')
        s.tap_to_phase('a',7)
        assert s.state()['map_book']==3
        s.key('m',90)
        s.until(lambda:s.stats()['track']==2 and s.state()['audio_off']==2)
        first=fresh_stats(s)
        begin=s.audio_time()
        tail=first
        wraps=0
        deadline=time.monotonic()+45
        while s.audio_time()-begin<31.0:
            if time.monotonic()>deadline:raise AssertionError('WAV stopped advancing')
            now=fresh_stats(s)
            assert now['track']==2 and now['playing'] and now['switches']==first['switches']
            wraps+=now['trackpos']<tail['trackpos']
            tail=now
    with wave.open(str(out/'audio.wav'),'rb') as w:
        assert w.getsampwidth()==2 and w.getnchannels()==2 and w.getframerate()==44100
        w.setpos(round(begin*w.getframerate()))
        levels=[]
        for _ in range(155):
            p=array.array('h',w.readframes(8820))
            assert len(p)==17640
            if sys.byteorder!='little':p.byteswap()
            levels.append(math.sqrt(sum(v*v for v in p)/len(p)))
    record('LOOP-02',wraps>=1 and min(levels)>100 and tail['audio']>first['audio'] and tail['ins']>first['ins'],
           'complete mountain loop in PL041 capture',
           f'track=2, wraps={wraps}, min RMS={min(levels):.2f}, windows={len(levels)}, frames={tail["audio"]-first["audio"]}')
