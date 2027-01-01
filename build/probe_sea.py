"""Probe: walk into the sea and dump the tail of the serial log."""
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


def wait_phase(s, wanted, timeout=15):
    deadline = time.time() + timeout
    while time.time() < deadline:
        if phase_of(s) in wanted:
            return phase_of(s)
        time.sleep(.25)
    return -1


s = Session(OUT)
try:
    wait_phase(s, (TITLE,), 25)
    s.key('down', 120); time.sleep(.2)
    s.key('down', 120); time.sleep(.2)
    s.key('down', 120); time.sleep(.2)
    s.key('z', 120); time.sleep(.8)          # TEST MODE -> route book
    print('after test mode', phase_of(s))
    s.key('z', 120); time.sleep(1.0)         # enter Nanhui
    print('map', phase_of(s), st(s).get('map_x'), st(s).get('map_y'))
    for tick in range(80):
        p = st(s)
        ph = phase_of(s)
        x, y = p.get('map_x'), p.get('map_y')
        if ph in (SEA_PORT, SEAWATCH):
            break
        if ph in (4, 6, 16):
            s.key('b', 110); time.sleep(.3); continue
        if x is None:
            time.sleep(.3); continue
        if abs(x - 9) <= 1 and abs(y - 1) <= 1 and not p.get('airborne'):
            s.key('z', 120); time.sleep(.7)
            print('dock z ->', phase_of(s))
            continue
        key = 'up' if y > 1 else ('down' if y < 1 else None)
        if x < 9:
            key = key or 'right'
        elif x > 9:
            key = key or 'left'
        if key is None:
            key = 'right'
        s.key(key, 110); time.sleep(.28)
    print('final phase', phase_of(s))
    s.screenshot('probe-sea.ppm')
    log = s.log()
    tail = [line for line in log.splitlines() if line.strip()][-14:]
    print('--- serial tail ---')
    for line in tail:
        print(line)
finally:
    try:
        s.close()
    except Exception:
        pass
