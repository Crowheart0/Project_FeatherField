"""Upgrade regressions. Only write synthetic disk fixtures before QEMU starts."""
import hashlib, struct, tempfile, time
from pathlib import Path
from device_audit import ready, capture, fresh_stats
from qemu_session import Session

V2, V3, STRIDE = 0xe00000, 0x1000000, 0x80000
MAGIC = 0x53415645

def fixture(path):
    # The initial ABI has 67 common words, no extra idle-event fields.
    short = [0]*106
    short[:8]=[0x46454154,13,1,0,9,3,2,16]
    short[31:38]=[1,2,4,2,2,1754,2]
    short[38:40]=[146,219]
    short[51:55]=[3,7,13,1]
    short[57]=1
    short[64:66]=[8,4]
    short[74:79]=[1,2,2,3,1]
    short[83:85]=[3,1]
    short[87:95]=[3,0,1,0,7,0,3,256]
    v2=bytearray(600)
    struct.pack_into('<II',v2,0,MAGIC,2)
    struct.pack_into('<I',v2,96,524288)
    struct.pack_into('<106I',v2,120,*short)
    with path.open('wb') as f:
        f.truncate(128*1024*1024)
        f.seek(V2);f.write(v2)
        # A header alone is insufficient. Corrupt a mask in an adjacent slot.
        struct.pack_into('<I',v2,120+38*4,0x400)
        struct.pack_into('<I',v2,120+94*4,257)
        f.seek(V2+0x70000);f.write(v2)
        f.seek(V3+2*STRIDE);f.write(struct.pack('<II',MAGIC,99))

def old_record(path,slot=0):
    with path.open('rb') as f:
        f.seek(V2+slot*0x70000)
        return hashlib.sha256(f.read(0x70000)).hexdigest()

def title_load(s):
    ready(s);s.press('down');s.tap_to_phase('a',13)
    s.until(lambda:s.state()['menu_screen']==2 and not s.state()['save_request'])

def import_slot(s,slot):
    for _ in range(5):
        if s.state()['menu_row']==slot:break
        s.press('down')
    s.press('a');s.until(lambda:s.state()['menu_screen']==9)
    s.press('a')
    s.until(lambda:s.state()['menu_screen']==11,timeout=6)
    s.tap_to_phase('a',7)

def test_import(out,record):
    with tempfile.TemporaryDirectory() as d:
        path=Path(d)/'fixture.ram';fixture(path)
        before=old_record(path)
        with Session(out/'import',path) as s:
            title_load(s)
            flags=[s.state()['save_slots_'+str(i)] for i in range(4)]
            capture(s,'slots')
            record('IMPORT-01',flags==[1,3,4,0],'slot status',f'v2/damaged/foreign/empty={flags}')
            s.press('a');s.until(lambda:s.state()['menu_screen']==9)
            capture(s,'confirm')
            s.press('b');s.until(lambda:s.state()['menu_screen']==2)
            assert s.state()['atlas_seen']==0
            import_slot(s,0)
            st=s.state();capture(s,'restored')
            ok=(st['region']==1 and st['unlocked']==2 and st['reward_flags']==3 and st['pin']==1
                and st['clean_count']==8 and st['flight_count']==4 and st['atlas_seen']==1690
                and st['day']==1 and not st['score'] and not st['seen'] and not st['assist']
                and st['gender']==1 and st['shirt']==3 and st['region_seen_0']==146)
            record('IMPORT-05',st['friends_0']==st['friends_1']==3 and not st['friends_2'],
                   'recover conversation and gift only',str([st[f'friends_{m}'] for m in range(3)]))
            record('IMPORT-02',ok,'progress only',str({k:st[k] for k in ['phase','region','unlocked','reward_flags','pin','atlas_seen','clean_count','flight_count','day','score','seen','assist','gender','shirt','region_seen_0']}))
            s.tap_to_phase('esc',13);s.press('down');s.press('a')
            s.until(lambda:s.state()['menu_screen']==1)
            s.press('a');s.until(lambda:s.state()['menu_screen']==10)
            s.press('b');s.until(lambda:s.state()['menu_screen']==1)
            s.press('up');s.press('a')
            s.until(lambda:s.state()['menu_screen']==0 and s.state()['save_slots_3']>>31)
        with Session(out/'reload',path) as s:
            title_load(s)
            assert s.state()['save_slots_0']==1
            s.press('up');s.press('a')
            s.until(lambda:s.state()['menu_screen']==0 and s.state()['reward_flags']==3)
            s.tap_to_phase('a',7)
            st=s.state()
            record('IMPORT-03',st['atlas_seen']==1690 and st['region']==1 and old_record(path)==before,
                   'save as new and reload',f"atlas={st['atlas_seen']}, map={st['region']}, original slot unchanged={old_record(path)==before}")

def test_restart(out,record):
    with Session(out) as s:
        ready(s);s.start_field();s.observe()
        s.until(lambda:s.state()['phase']==1)
        base=s.state()
        s.tap_to_phase('ret',22);capture(s,'restart')
        s.press('ret');s.tap_to_phase('b',1)
        after=s.state()
        assert all(after[k]==base[k] for k in ['day','score','energy','seen','region_seen_0','stamps'])
        s.tap_to_phase('ret',22);s.tap_to_phase('a',1)
        st=s.state()
        record('REPLAY-01',base['score']==6 and not st['seen'] and not st['score'] and st['region_seen_0']==1
               and st['energy']==9 and st['atlas_seen']==1,'trip scoped',
               f"score={base['score']}->{after['score']}->{st['score']}, trip={st['seen']}, site={st['region_seen_0']}")

def test_marks(out,record):
    with Session(out) as s:
        ready(s)
        s.press('up');s.tap_to_phase('a',10);s.tap_to_phase('a',7)
        s.walk('right',3);s.walk('up',2);s.walk('right',4);s.walk('up')
        s.tap_to_phase('a',14);s.tap_to_phase('a',7);s.tap_to_phase('a',8)
        s.press('a');s.press('a')
        assert s.state()['guide_step']==2 and s.state()['reply']==0
        inner=capture(s,'inner')
        s.press('right')
        assert s.state()['reply']==1 and s.state()['sea_route']==0
        outer=capture(s,'outer')
        for _ in range(3):s.press('a')
        s.press('left');s.press('a')
        reread=s.state()
        capture(s,'replay_route')
        s.tap_to_phase('ret',15)
        assert s.state()['sea_route']==1
        record('VOYAGE-06',reread['guide_step']==5 and reread['reply']==1 and s.state()['sea_route']==1,
               'replay preserves route',f"page={reread['guide_step']} reply={reread['reply']} route={s.state()['sea_route']}")
        s.tap_to_phase('ret',22)
        frozen=s.state()['sea_clock']
        time.sleep(.5)
        still=s.state()['sea_clock']
        s.tap_to_phase('b',15)
        record('VOYAGE-03',inner.tobytes()!=outer.tobytes() and frozen==still and s.state()['sea_route']==1,
               'picker and clock',f'route=0->1, clock={frozen}->{still}, phase={s.state()["phase"]}')
        legs=[]
        for day in (1,2,3):
            # A real keyboard edge while a bird crosses the centre of the glass.
            deadline=time.monotonic()+14
            while time.monotonic()<deadline:
                st=s.state()
                if st['sea_day']!=day or st['sea_count']:break
                if any(st[f'flock_{i}_state']==0 and 91*16<=st[f'flock_{i}_x']<=149*16 for i in range(6)):
                    s.press('a')
                else:time.sleep(.035)
            st=s.state()
            assert st['sea_day']==day and st['sea_count']>0, (day,st['sea_day'],st['sea_count'])
            # A slow full sea repaint may outlast press()'s retry interval.
            # One B edge must end exactly one watch.
            s.key('b',100)
            s.until(lambda:s.state()['sea_day']==day+1,timeout=6)
            time.sleep(.15)
            st=s.state()
            legs.append((st['productive_legs'],st['sea_gift'],st['gift_ping'],st['cleared_mask']>>12))
        capture(s,'sea-result')
        record('VOYAGE-04',legs==[(1,0,0,0),(2,1,1,0),(3,1,1,1)] and st['phase']==2 and bool(st['badges']&(1<<16)),
               'effective sessions',f'legs/gift/pings/clear={legs}, badges={st["badges"]:#x}')

def previous_disk(path):
    # A previous release with progress through Liaoning but no radio yet.
    image=bytearray(0x78470)
    struct.pack_into('<I',image,88,0x80000)
    state=[0]*171
    state[:7]=[0x46454154,13,0,0,9,1,0]
    state[31:33]=[11,11]
    state[51]=4095;state[54]=11;state[58]=0x924
    state[96:100]=[7,0,3,256]
    struct.pack_into('<171I',image,112,*state)
    h=2166136261
    for byte in image:h=((h^byte)*16777619)&0xffffffff
    with path.open('wb') as f:
        f.truncate(128*1024*1024)
        for i,(rom,checksum) in enumerate([(0x66d67f18,h),(0x66d67f18,h^1),(0x12345678,h)]):
            f.seek(V3+i*STRIDE)
            f.write(struct.pack('<5I',MAGIC,3,len(image),rom,checksum))
            f.write(image)

def test_radio(out,record):
    from device_cases import _wav_rms_tail
    with tempfile.TemporaryDirectory() as d:
        path=Path(d)/'older.ram';previous_disk(path)
        with Session(out,path) as s:
            title_load(s)
            flags=[s.state()['save_slots_'+str(i)] for i in range(4)]
            capture(s,'previous')
            assert flags==[2,3,4,0],flags
            import_slot(s,0)
            st=s.state()
            record('IMPORT-04',st['map_book']==11 and st['cleared_mask']==4095 and not st['bonus_track']
                   and not st['assist'],'previous v3',f'status={flags}, map={st["map_book"]}, cleared={st["cleared_mask"]}')
            s.until(lambda:s.stats()['track']==4)
            s.tap_to_phase('a',8);s.tap_to_phase('a',18)
            capture(s,'radio')
            s.tap_to_phase('a',7)
            s.until(lambda:s.stats()['track']==6)
            s.key('m',80)
            s.until(lambda:s.state()['audio_off']&2)
            start=fresh_stats(s)
            time.sleep(1.6)
            rms=_wav_rms_tail(s.wav,1)
            end=fresh_stats(s)
            s.travel(10);s.until(lambda:s.stats()['track']==4)
            s.travel(11);s.until(lambda:s.stats()['track']==6)
            record('RADIO-01',s.state()['bonus_track']==2048 and end['trackpos']>start['trackpos']
                   and rms>100 and end['track']==6,'radio waveform',
                   f'tracks=4->6->4->6, position={start["trackpos"]}->{end["trackpos"]}, rms={rms:.1f}')
