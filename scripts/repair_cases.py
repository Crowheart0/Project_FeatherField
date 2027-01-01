"""Regression scenarios for the post-fieldbook review. All disks are temporary."""
from pathlib import Path
import struct
import tempfile
import time
from qemu_session import Session
from device_audit import ready, capture, fresh_stats
from upgrade_cases import previous_disk, import_slot, V3, STRIDE, MAGIC, title_load
from fieldbook_cases import dock, done


def album_disk(path):
    previous_disk(path)
    with path.open('r+b') as f:
        f.seek(V3+20)
        data=bytearray(f.read(0x78470))
        # Fixed word offsets of the 355-word, pre-repair cartridge.
        for i,v in [(31,0),(54,0),(36,1),(87,1),(92,4095),(105,4095),(174,30),
                    (185,1),(186,1),(187,1),(191,1),(200,3),(207,1),(208,8),
                    (247,15),(286,1),(325,4),(337,2),(349,1)]:
            struct.pack_into('<I',data,112+4*i,v)
        h=2166136261
        for byte in data:
            h=((h^byte)*16777619)&0xffffffff
        f.seek(V3+12)
        f.write(struct.pack('<II',0x53d805fd,h))
        f.write(data)
        # The interim build appended volatile quit and tracking controls.
        # Loading an album from it must never resume those controls.
        struct.pack_into('<I',data,112+4*99,257)
        struct.pack_into('<III',data,112+4*355,1,6,1)
        h=2166136261
        for byte in data:
            h=((h^byte)*16777619)&0xffffffff
        f.seek(V3+STRIDE)
        f.write(struct.pack('<5I',MAGIC,3,len(data),0xb5d800e8,h))
        f.write(data)


def test_menu(out,record):
    with tempfile.TemporaryDirectory() as folder:
        path=Path(folder)/'album.ram'
        album_disk(path)
        with Session(out,path) as s:
            def track():
                st=fresh_stats(s)
                return st['track'],st['switches']
            ready(s)
            title=[track()]
            title_load(s)
            title.append(track())
            s.tap_to_phase('b',0)
            title.append(track())
            s.tap_to_phase('a',13)
            s.until(lambda:s.state()['menu_screen']==2)
            import_slot(s,0)
            st=s.state()
            keys='friends_0 friends_1 squad favorite first_photo best_photo photo_0 behavior_0 origin_0 visits_0 seasonal_0 record_count trail_mode'.split()
            actual=[st[k] for k in keys]
            s.tap_to_phase('esc',13)
            s.until(lambda:s.state()['menu_screen']==0)
            s.press('down')
            s.press('down')
            s.press('a')
            s.until(lambda:s.state()['menu_screen']==2)
            import_slot(s,1)
            again=s.state()
            controls=[again[k] for k in ('quit_after_save','deck_follow','plan_gold')]
            record('IMPORT-06',actual==[7,2,30,1,1,1,15,8,1,2,1,1,1] and
                   [again[k] for k in keys]==actual and controls==[0,0,0],
                   'import persistent albums only',f'{dict(zip(keys,actual))}, second controls={controls}')
            dock(s)
            s.tap_to_phase('a',14)
            sea=[track()]
            s.tap_to_phase('tab',24)
            sea.append(track())
            s.tap_to_phase('b',14)
            sea.append(track())
            record('TRACK-03',len(set(title))==len(set(sea))==1 and title[0][0]==0 and sea[0][0]==5,
                   'track and switches stable',f'title={title} port={sea}')
            results={}
            for key,event in [('p','MUSIC'),('m','SOUND EFFECTS'),('f5','SNAPSHOT SAVED'),
                              ('f9','SNAPSHOT RESTORED'),('f10','MONITOR')]:
                name='EVENT '+event
                base=s.log().count(name)
                for down in (True,True,True,False):
                    s.set_keys({key},down)
                    time.sleep(.18)
                n=s.log().count(name)-base
                s.key(key,90)
                s.until(lambda:s.log().count(name)>base+n)
                results[key]=(n,s.log().count(name)-base)
            record('INPUT-06',all(pair==(1,2) for pair in results.values()),'one event per press',str(results))


def test_quit(out,record):
    with tempfile.TemporaryDirectory() as folder:
        path=Path(folder)/'quit.ram'
        with Session(out/'walk',path) as s:
            ready(s)
            s.start_field()
            s.observe()
            s.until(lambda:s.state()['phase']==1)
            s.tap_to_phase('tab',3)
            s.tap_to_phase('b',7)
            s.tap_to_phase('a',8)
            for _ in range(5):
                s.press('a')
            time.sleep(.3)
            capture(s,'offer')
            s.tap_to_phase('tab',1)
            booked=s.state()['reminder']
            s.press('down')
            s.observe()
            s.until(lambda:s.state()['phase']==1)
            st=s.state()
            record('GUIDE-05',booked==2 and st['seen']==3 and not st['reminder'] and
                   not st['friends_0']&4 and st['photo_flags']&4,
                   'alternate booked, no early credit',
                   f"slot={booked} seen={st['seen']} friends={st['friends_0']} flags={st['photo_flags']}")
            for cancel in (True,False):
                s.tap_to_phase('esc',13)
                s.until(lambda:s.state()['menu_screen']==0)
                s.press('up')
                s.press('a')
                s.until(lambda:s.state()['menu_screen']==12)
                if cancel:
                    capture(s,'confirm')
                    s.tap_to_phase('b',1)
                    assert s.state()['record_count']==2
            s.press('a')
            s.until(lambda:s.state()['menu_screen']==1)
            s.key('a',100)
            s.until(lambda:s.state()['phase']==0)
            ready(s)
        with Session(out/'reload',path) as s:
            title_load(s)
            s.press('a')
            done(s)
            s.tap_to_phase('a',1)
            restored=s.state()
            keys=['score','seen','energy','photo_0','record_count']
            record('SAFE-05',all(st[k]==restored[k] for k in keys) and restored['record_count']==2
                   and not restored['quit_after_save'],'restart and reopen',
                   str({k:(st[k],restored[k]) for k in keys}))
