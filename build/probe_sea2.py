"""Probe: walk to the Nanhui wharf with direction probing and dump the serial tail."""
import re
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
from qemu_session import Session  # noqa: E402

TITLE, OVERWORLD, ROUTES, SEA_PORT, SEAWATCH = 0, 7, 10, 14, 15
OUT = ROOT / 'build' / 'romshots'


def phase_of(s):
    found = re.findall(r'phase=(\d+)', s.log())
    return int(found[-1]) if found else -1


def st(s):
    try:
        return s.state()
    except Exception:
        return {}


def wait_phase(s, wanted, timeout=25):
    deadline = time.time() + timeout
    while time.time() < deadline:
        if phase_of(s) in wanted:
            return phase_of(s)
        time.sleep(.25)
    return -1


s = Session(OUT)
ok = False
try:
    wait_phase(s, (TITLE,))
    for _ in range(3):
        s.key('down', 110)
        time.sleep(.15)
    s.key('z', 110)
    time.sleep(.9)
    s.key('z', 110)
    time.sleep(1.1)
    p = st(s)
    print('map', phase_of(s), p.get('map_x'), p.get('map_y'))
    target = (9, 1)
    blocked = {}
    for _ in range(120):
        ph = phase_of(s)
        if ph in (SEA_PORT, SEAWATCH):
            ok = True
            break
        if ph in (4, 6, 16):
            s.key('b', 100)
            time.sleep(.3)
            continue
        p = st(s)
        x, y = p.get('map_x'), p.get('map_y')
        if x is None:
            time.sleep(.3)
            continue
        if (x, y) == target:
            s.key('z', 110)
            time.sleep(.9)
            print('dock z ->', phase_of(s))
            continue
        order = []
        if y > target[1]:
            order.append('up')
        if x < target[0]:
            order.append('right')
        if x > target[0]:
            order.append('left')
        if y < target[1]:
            order.append('down')
        for d in ('up', 'right', 'down', 'left'):
            if d not in order:
                order.append(d)
        moved = False
        for d in order:
            if (x, y, d) in blocked:
                continue
            s.key(d, 100)
            time.sleep(.26)
            q = st(s)
            if (q.get('map_x'), q.get('map_y')) != (x, y):
                moved = True
                break
            blocked[(x, y, d)] = True
        if not moved:
            print('stuck at', x, y)
            break
    print('final phase', phase_of(s), 'sea', ok)
    for step in range(6):
        ph = phase_of(s)
        if ph == SEAWATCH:
            break
        s.key('z', 110)
        time.sleep(2.2)
        p = st(s)
        print('step', step, 'phase', phase_of(s), 'region', p.get('map_region'),
              'x', p.get('map_x'), 'y', p.get('map_y'))
    time.sleep(4.0)
    s.screenshot('probe-sea2.ppm')
    log = s.log()
    print('--- fault lines ---')
    for line in log.splitlines():
        if 'FAULT' in line or 'fault=1' in line:
            print(line)
    print('--- tail ---')
    for line in [l for l in log.splitlines() if l.strip()][-8:]:
        print(line)
finally:
    try:
        s.close()
    except Exception:
        pass
