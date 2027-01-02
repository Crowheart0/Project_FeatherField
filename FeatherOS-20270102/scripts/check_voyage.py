#!/usr/bin/env python3
"""G13: sign four guides onto the sea crew, weigh anchor, and clear the
pelagic run - all through player-accessible controls in real QEMU."""
import hashlib
import json
import shutil
import tempfile
import time
from pathlib import Path
from PIL import Image
from qemu_session import ROOT, Session
from qa.journey import photograph, route_data


def capture(s, out, name):
    Image.open(s.screenshot(name+'.ppm')).save(out/(name+'.png'))


def survey_plan(s, slots, row):
    # Keep the original targets, including Jiangsu's boss. Plan the hours
    # from this ROM's rules, then operate the camera with real key edges.
    goal, boss = row[:2]
    assert len(slots) >= goal and (boss == 9 or boss in slots), (slots, goal, boss)
    for slot in sorted(slots, key=lambda i: row[3+i]):
        hour = row[3+slot]
        photograph(s, slot, hour, slot == boss, False, row)
        st = s.state()
        assert not st['assist'] and st['seen'] & (1 << slot)
        if slot == boss:
            assert st['boss_mask'] & (1 << st['region'])
        print('PLAN', st['region'], slot, 'day', st['day'], 'time', st['time'],
              'energy', st['energy'], 'seen', hex(st['seen']), flush=True)


def signed(n):
    return n - 2**32 if n >= 2**31 else n


def seawatch(s):
    # The glass moves. Aim inside its live radius, leaving a small margin
    # for motion while the key travels through PL050 and the guest queue.
    marked = set()
    counts = []
    for day in (1, 2, 3):
        deadline = time.monotonic() + 80
        while time.monotonic() < deadline:
            st = s.state()
            assert st['phase'] == 15 and st['sea_day'] == day and st['scope'] == 0
            if st['sea_count'] and (len(marked) >= 3 or st['sea_clock'] >= 780):
                break
            cx = 120 + signed(st['sea_pan'])
            if any(st[f'flock_{i}_state'] == 0 and
                   ((signed(st[f'flock_{i}_x']) >> 4)-cx)**2 +
                   (st[f'flock_{i}_y']-80)**2 <= 41**2 for i in range(6)):
                s.key('z', 80)
                time.sleep(.23)
                after = s.state()
                if after['sea_count'] > st['sea_count']:
                    # Another bird may cross in front. Count the real capture.
                    marked.add(after['sea_mark_id'])
                    print('SEA mark', day, after['sea_mark_id'], 'count', after['sea_count'], flush=True)
            else:
                time.sleep(.045)
        else:
            raise TimeoutError(('seawatch', day, st['sea_clock']))
        counts.append(st['sea_count'])
        s.key('x', 100)
        s.until(lambda: s.state()['sea_day'] == day+1, timeout=6)
        time.sleep(.15)
    return marked, counts


def talk_gift(s):
    s.tap_to_phase('z', 8)
    s.until(lambda: s.state()['guide_step'] == 0)
    for _ in range(8):
        s.press('z')
    s.until(lambda: s.state()['phase'] == 18)
    s.press('a')
    s.until(lambda: s.state()['phase'] == 7)


def talk_crew(s):
    s.tap_to_phase('z', 8)
    s.until(lambda: s.state()['guide_step'] == 0)
    for _ in range(6):
        s.press('z')
    s.until(lambda: s.state()['guide_step'] == 6)
    s.press('z')
    s.until(lambda: s.state()['phase'] == 1)


def to_map(s):
    s.tap_to_phase('shift_r', 3)
    s.tap_to_phase('x', 7)


def main():
    out = ROOT/'tests/voyage'
    out.mkdir(exist_ok=True)
    raw = ROOT/'build/voyage-session'
    with tempfile.TemporaryDirectory() as folder:
        data = route_data(Path(folder))
    with Session(raw) as s:
        s.until(lambda: s.stats().get('phase') == 0)
        s.tap_to_phase('ret', 7)
        print('STEP on-map', flush=True)
        # Nanhui: three birds, JIU's parting gift, then her signature.
        s.tap_to_phase('z', 8)
        s.tap_to_phase('ret', 1)
        print('STEP survey-start', s.state()['trip_region'], flush=True)
        survey_plan(s, [0, 4, 8], data[0])
        print('STEP survey-done', hex(s.state()['seen']), s.state()['energy'], flush=True)
        assert s.state()['cleared_mask'] & 1, s.state()
        to_map(s)
        print('STEP to-map', flush=True)
        talk_gift(s)
        print('STEP gift', hex(s.state()['reward_flags']), s.state()['pin'], flush=True)
        talk_crew(s)
        assert s.state()['crew'] & 1, s.state()
        # Zhejiang, Jiangsu (with the boss), Fujian: gifts and signatures.
        for region, plan in [(1, [0, 1, 2, 3]), (2, [0, 1, 3, 4, 5]), (3, [0, 1, 2])]:
            s.travel(region)
            time.sleep(.4)
            capture(s, out, f'map-{region+1}')
            s.tap_to_phase('z', 8)
            s.tap_to_phase('ret', 1)
            survey_plan(s, plan, data[region])
            assert s.state()['cleared_mask'] & (1 << region), s.state()
            to_map(s)
            talk_gift(s)
            talk_crew(s)
            assert s.state()['crew'] & (1 << region), s.state()
        assert s.state()['crew'].bit_count() == 4, s.state()
        # Back to Nanhui; walk to the wharf and weigh anchor.
        s.travel(0)
        time.sleep(.4)
        s.walk('right', 3)
        s.walk('up', 2)
        s.walk('right', 4)
        s.walk('up', 1)
        s.tap_to_phase('z', 14)
        capture(s, out, 'sea-port')
        s.press('z')
        s.until(lambda: s.state()['map_book'] == 12)
        time.sleep(.4)
        capture(s, out, 'sea-deck')
        # The current cartridge uses one binocular and horizontal panning.
        s.tap_to_phase('z', 8)
        s.press('z')
        s.press('z')
        s.until(lambda: s.state()['guide_step'] == 2)
        s.press('right')
        s.tap_to_phase('ret', 15)
        assert s.state()['sea_route'] == 1
        s.until(lambda: s.state()['phase'] == 15)
        assert s.state()['sea_day'] == 1, s.state()
        print('SEA seawatch open', s.state()['sea_day'], flush=True)
        time.sleep(.6)
        capture(s, out, 'seawatch')
        origin=s.state()['sea_pan']
        s.press('right')
        s.until(lambda: s.state()['sea_pan'] != origin)
        assert s.state()['scope']==0
        capture(s, out, 'seawatch-pan')
        panned = signed(s.state()['sea_pan'])
        s.press('left')
        s.until(lambda: signed(s.state()['sea_pan']) < panned)
        assert s.state()['phase']==15 and s.state()['scope']==0
        marked, counts = seawatch(s)
        s.until(lambda: s.state()['phase'] == 2)
        st = s.state()
        assert st['productive_legs'] == 3 and min(counts) > 0 and max(counts) == st['sea_best']
        assert not st['assist'] and st['seen'].bit_count() >= 3
        assert len(marked) >= 3, (marked, st)
        assert st['cleared_mask'] & (1 << 12) and st['badges'] & (1 << 16), st
        assert st['sea_best'] >= 1 and st['seen'].bit_count() >= 1, st
        print('SEA seawatch done, marked', sorted(marked), 'best', st['sea_best'], flush=True)
        time.sleep(.3)
        capture(s, out, 'sea-results')
        s.tap_to_phase('x', 7)
        # The stern gangplank brings the boat home to Nanhui.
        for _ in range(6):
            s.walk('right', 1)
            if s.state()['map_book'] == 0:
                break
        if s.state()['map_book'] != 0:
            s.walk('down', 1)
            for _ in range(4):
                s.walk('right', 1)
                if s.state()['map_book'] == 0:
                    break
        assert s.state()['map_book'] == 0 and s.state()['region'] == 0, s.state()
        # The west edge walks back to the previous map.
        s.travel(1)
        time.sleep(.4)
        for _ in range(6):
            s.walk('left', 1)
            if s.state()['map_book'] == 0:
                break
        assert s.state()['map_book'] == 0, s.state()
        print('SEA west edge returns to the previous map', flush=True)
    shutil.copyfile(raw/'events.json', out/'events.json')
    (out/'summary.json').write_text(json.dumps({'id': 'G13', 'status': 'PASS',
        'method': 'QEMU keyboard input and read-only guest state',
        'sea_marked': sorted(marked), 'leg_counts': counts, 'sea_route': st['sea_route'],
        'sea_best': st['sea_best'], 'crew': st['crew'], 'cleared_mask': st['cleared_mask'],
        'sha256_rom': hashlib.sha256((ROOT/'build/feather.gba').read_bytes()).hexdigest()}, indent=2)+'\n')
    print('PASS G13: four signatures weigh anchor; the pelagic run is cleared and the boat comes home.')


if __name__ == '__main__':
    main()
