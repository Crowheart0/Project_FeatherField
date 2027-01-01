"""Field book and wharf regressions. Only the historical fixture edits a disk,
before QEMU starts. All live transitions use keyboard events."""
from pathlib import Path
import struct
import tempfile
import time
from device_audit import ready, capture
from qemu_session import Session
from upgrade_cases import previous_disk, V3, STRIDE, title_load, import_slot


def menu(s, row):
    s.tap_to_phase('esc', 13)
    s.until(lambda: s.state()['menu_screen'] == 0)
    for _ in range(row):
        s.press('down')
    s.press('a')
    s.until(lambda: s.state()['menu_screen'] == row)


def done(s):
    s.until(lambda: s.state()['menu_screen'] == 0 and not s.state()['save_request'])
    assert not s.state()['save_result']


def slot_bytes(path):
    with path.open('rb') as f:
        f.seek(V3)
        return f.read(STRIDE)


def test_prints(out, record):
    with tempfile.TemporaryDirectory() as d:
        path = Path(d) / 'prints.ram'
        with Session(out/'field', path) as s:
            ready(s)
            s.start_field()
            s.observe()
            s.until(lambda: s.state()['phase'] == 1)
            s.tap_to_phase('tab', 3)
            s.tap_to_phase('up', 23)
            st = s.state()
            shot = st['photo_0']
            assert shot and st['behavior_0'] and st['first_photo'] == 1
            s.press('a')
            pages = []
            for i in range(5):
                if i:
                    s.press('down')
                if i == 1:
                    s.press('a')
                assert s.state()['book_page'] == i
                time.sleep(.15)
                pages.append(capture(s, 'page'+str(i)).tobytes())
            s.tap_to_phase('b', 3)
            s.tap_to_phase('tab', 1)
            menu(s, 1)
            s.press('a')
            done(s)
        before = slot_bytes(path)
        with Session(out/'restore', path) as s:
            title_load(s)
            s.tap_to_phase('b', 0)
            s.tap_to_phase('a', 13)
            s.until(lambda: s.state()['menu_screen'] == 2)
            s.press('a')
            done(s)
            s.tap_to_phase('a', 1)
            st = s.state()
            record('BOOK-03', len(set(pages)) == 5 and st['photo_0'] == shot and
                   st['favorite'] == st['trail_mode'] == st['record_count'] == 1,
                   '5 pages and persistent print', f"pages={len(set(pages))}, print={shot}, favorite={st['favorite']}, trail={st['trail_mode']}")
            menu(s, 1)
            s.press('a')
            s.until(lambda: s.state()['menu_screen'] == 10)
            capture(s, 'confirm')
            s.press('a')
            assert s.state()['menu_screen'] == 10
            s.press('b')
            s.until(lambda: s.state()['menu_screen'] == 1)
            unchanged = before == slot_bytes(path)
            s.press('a')
            s.press('ret')
            done(s)
            record('SAFE-03', unchanged and s.state()['save_slots_0'] >> 31,
                   'cancel protects slot', f'title returned, A twice blocked, unchanged={unchanged}, Enter accepted')
            s.tap_to_phase('a', 1)
            s.press('down')
            s.tap_to_phase('a', 16)
            s.press('a')
            assert s.state()['phase'] == 16
            capture(s, 'clue')
            for _ in range(12):
                v = s.state()
                if v['phase'] != 16:
                    break
                dx = (v['bird_x']-v['camera_x']+2**31)%2**32-2**31
                s.press('left' if dx < 0 else 'right')
                s.press('a')
            v = s.state()
            record('TRAIL-02', v['phase'] in (4, 6) and v['trail_solved'] == 1,
                   'search before focus', f"phase={v['phase']}, solved={v['trail_solved']}")


def dock(s):
    s.walk('right', 3)
    s.walk('up', 2)
    s.walk('right', 4)


def test_clocks(out, record):
    with Session(out) as s:
        ready(s)
        s.press('up')
        s.tap_to_phase('a', 10)
        s.tap_to_phase('a', 7)
        dock(s)
        s.walk('up')
        s.tap_to_phase('tab', 3)
        s.tap_to_phase('b', 7)
        time.sleep(.25)
        top = (20, 36, 620, 76)
        ref = capture(s, 'header').crop(top)
        s.walk('right')
        s.until(lambda: s.state()['flush_ticks'] < 1680)
        st = s.state()
        same = ref.tobytes() == capture(s, 'after').crop(top).tobytes()
        record('PERCH-03', same and st['map_x'] == 10 and st['map_y'] == 1 and st['flush_ticks'] > 0,
               'header stable', f"same={same}, flight timer={st['flush_ticks']}")
        s.walk('left')
        s.tap_to_phase('a', 14)
        s.tap_to_phase('a', 7)
        s.tap_to_phase('a', 8)
        s.tap_to_phase('ret', 15)
        s.until(lambda: s.state()['sea_clock'] > 80)
        samples = []
        for i in range(3):
            s.key('f5', 70)
            s.until(lambda: s.log().count('EVENT SNAPSHOT SAVED') > i)
            saved = s.state()['sea_clock']
            time.sleep(2.1)
            later = s.state()['sea_clock']
            t = time.monotonic()
            s.key('f9', 70)
            s.until(lambda: s.log().count('EVENT SNAPSHOT RESTORED') > i)
            time.sleep(.15)
            restored = s.state()['sea_clock']
            drift = round(restored-saved-60*(time.monotonic()-t), 1)
            samples.append((saved, later, restored, drift))
        record('CLOCK-01', all(b-a > 70 and a-12 <= c < b and abs(d) < 24 for a,b,c,d in samples),
               'real elapsed ticks only', f'saved, later, restored, excess={samples}')
        s.press('b')
        s.press('b')
        s.until(lambda: s.state()['sea_day'] == 3)
        menu(s, 1)
        s.press('down')
        s.press('a')
        done(s)
        day = (s.state()['save_slots_1'] >> 16) & 15
        s.tap_to_phase('a', 15)
        s.press('b')
        s.until(lambda: s.state()['phase'] == 2)
        menu(s, 1)
        s.press('a')
        done(s)
        finish = (s.state()['save_slots_0'] >> 16) & 15
        s.tap_to_phase('a', 2)
        menu(s, 2)
        capture(s, 'night')
        s.press('down')
        s.press('a')
        done(s)
        s.tap_to_phase('a', 15)
        loaded = s.state()['sea_day']
        record('VOYAGE-05', (day,finish,loaded) == (3,15,3), 'D3 / DONE / D3',
               f'day={day}, report={finish}, loaded={loaded}')


def test_team(out, record):
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder)/'crew.ram'
        previous_disk(path)
        with path.open('r+b') as f:
            f.seek(V3+20)
            data = bytearray(f.read(0x78470))
            for i,v in [(31,0),(54,0),(92,4095),(105,4095)]:
                struct.pack_into('<I', data, 112+4*i, v)
            h = 2166136261
            for b in data:
                h = ((h^b)*16777619)&0xffffffff
            f.seek(V3+12)
            f.write(struct.pack('<II', 0x634957c9, h))
            f.write(data)
        with Session(out, path) as s:
            title_load(s)
            import_slot(s, 0)
            dock(s)
            s.tap_to_phase('a', 14)
            pages = []
            for j in range(3):
                if j:
                    s.press('right')
                time.sleep(.18)
                pages.append(capture(s, 'crew'+str(j)).tobytes())
            s.tap_to_phase('tab', 24)
            s.press('a')
            for _ in range(4):
                s.press('down')
            s.press('a')
            capture(s, 'team')
            s.tap_to_phase('ret', 14)
            s.tap_to_phase('a', 7)
            st = s.state()
            record('CREW-02', len(set(pages)) == 3 and st['crew'] == 4095 and st['squad'] == 30 and
                   st['map_book'] == 12 and st['record_count'] == 0,
                   'previous ROM, three pages, chosen four', f"pages={len(set(pages))}, crew={st['crew']}, squad={st['squad']}, prints={st['record_count']}")
