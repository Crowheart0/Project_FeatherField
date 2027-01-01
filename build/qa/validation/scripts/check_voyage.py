#!/usr/bin/env python3
"""G13: sign four guides onto the sea crew, weigh anchor, and clear the
pelagic run - all through player-accessible controls in real QEMU."""
import hashlib
import json
import shutil
import time
from PIL import Image
from qemu_session import ROOT, Session


def capture(s, out, name):
    Image.open(s.screenshot(name+'.ppm')).save(out/(name+'.png'))


def choose(s, slot):
    for field, key, target in [('habitat', 'right', slot//3), ('selection', 'down', slot % 3)]:
        for _ in range(6):
            if s.state()[field] == target:
                break
            s.key(key, 120)
            time.sleep(.27)
        else:
            raise RuntimeError(('Cannot select', slot, field, s.state()))


def observe_at(s, slot, gold=False):
    choose(s, slot)
    s.observe(gold=gold)
    s.until(lambda: s.state()['phase'] == 1)


def rest(s, days=1):
    for _ in range(days):
        s.key('x', 130)
        time.sleep(.25)
    s.until(lambda: s.state()['phase'] == 1)


def survey_plan(s, plan):
    for item in plan:
        if isinstance(item, tuple) and item[0] == 'rest':
            rest(s, item[1])
            continue
        if s.state()['energy'] < 2:
            rest(s)
        st = s.state()
        print('PLAN', item, 'day', st['day'], 'time', st['time'], 'energy', st['energy'],
              'seen', hex(st['seen']), flush=True)
        observe_at(s, item)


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
    with Session(raw) as s:
        s.until(lambda: s.stats().get('phase') == 0)
        s.tap_to_phase('ret', 7)
        print('STEP on-map', flush=True)
        # Nanhui: three birds, JIU's parting gift, then her signature.
        s.tap_to_phase('z', 8)
        s.tap_to_phase('ret', 1)
        print('STEP survey-start', s.state()['trip_region'], flush=True)
        survey_plan(s, [0, 4, 8])
        print('STEP survey-done', hex(s.state()['seen']), s.state()['energy'], flush=True)
        assert s.state()['cleared_mask'] & 1, s.state()
        to_map(s)
        print('STEP to-map', flush=True)
        talk_gift(s)
        print('STEP gift', hex(s.state()['reward_flags']), s.state()['pin'], flush=True)
        talk_crew(s)
        assert s.state()['crew'] & 1, s.state()
        # Zhejiang, Jiangsu (with the boss), Fujian: gifts and signatures.
        for region, plan, boss in [(1, [0, 1, ('rest', 2), 2, 3], False),
                                   (2, [0, 1, ('rest', 1), 3, 4, ('rest', 1), 5], True),
                                   (3, [0, 1, ('rest', 2), 2], False)]:
            s.travel(region)
            time.sleep(.4)
            capture(s, out, f'map-{region+1}')
            s.tap_to_phase('z', 8)
            s.tap_to_phase('ret', 1)
            for item in plan:
                if isinstance(item, tuple) and item[0] == 'rest':
                    rest(s, item[1])
                    continue
                if s.state()['energy'] < 2:
                    rest(s)
                observe_at(s, item, gold=boss and item == 5)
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
        # The captain opens a seawatch: three long sessions, two scopes.
        s.tap_to_phase('z', 8)
        s.tap_to_phase('ret', 15)
        s.until(lambda: s.state()['phase'] == 15)
        assert s.state()['sea_day'] == 1, s.state()
        print('SEA seawatch open', s.state()['sea_day'], flush=True)
        time.sleep(.6)
        capture(s, out, 'seawatch')
        s.press('tab')  # the monocular zooms and narrows the window
        s.until(lambda: s.state()['scope'] == 1)
        time.sleep(.6)
        capture(s, out, 'seawatch-mono')
        s.press('tab')
        s.until(lambda: s.state()['scope'] == 0)
        marked = set()
        for session in range(3):
            deadline = time.monotonic() + 80
            while time.monotonic() < deadline and len(marked) < 9:
                st = s.state()
                for i in range(6):
                    state = st[f'flock_{i}_state']
                    species = st[f'flock_{i}_species']
                    x = st[f'flock_{i}_x']
                    if x >= 2**31:
                        x -= 2**32
                    px, y = x >> 4, st[f'flock_{i}_y']
                    if state == 0 and (px-120)**2 + (y-58)**2 <= 55*55:
                        before = st['sea_count']
                        s.press('z')
                        time.sleep(.15)
                        after = s.state()
                        if after['sea_count'] > before:
                            marked.add(species)
                            print('SEA mark', species, 'count', after['sea_count'], flush=True)
                        break
                time.sleep(.05)
            s.press('x')  # end the session early; the best run carries over
            time.sleep(.4)
        s.until(lambda: s.state()['phase'] == 2)
        st = s.state()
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
        'sha256_rom': hashlib.sha256((ROOT/'build/feather.gba').read_bytes()).hexdigest()}, indent=2)+'\n')
    print('PASS G13: four signatures weigh anchor; the pelagic run is cleared and the boat comes home.')


if __name__ == '__main__':
    main()
