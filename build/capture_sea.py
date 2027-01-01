"""ROM screenshots for the revised sea watch, route book and About page."""
import re
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
from qemu_session import Session  # noqa: E402

TITLE, OVERWORLD, ROUTES, ABOUT, SEA_PORT, SEAWATCH = 0, 7, 10, 17, 14, 15
OUT = ROOT / 'build' / 'romshots'
OUT.mkdir(exist_ok=True)


def phase_of(s):
    found = re.findall(r'phase=(\d+)', s.log())
    return int(found[-1]) if found else -1


def st(s):
    try:
        return s.state()
    except Exception:
        return {}


def wait_phase(s, wanted, timeout=12):
    deadline = time.time() + timeout
    while time.time() < deadline:
        if phase_of(s) in wanted:
            return phase_of(s)
        time.sleep(.25)
    raise AssertionError(('phase', phase_of(s), 'wanted', wanted))


s = Session(OUT)
try:
    wait_phase(s, (TITLE,), 25)
    print('boot   phase', phase_of(s))
    s.key('down', 120); time.sleep(.3)
    s.key('down', 120); time.sleep(.3)
    s.key('z', 120); time.sleep(.6)
    wait_phase(s, (ABOUT,))
    s.screenshot('rom-about.ppm')
    print('about  phase', phase_of(s))

    s.key('x', 120); time.sleep(.5)
    wait_phase(s, (TITLE,))
    s.key('down', 120); time.sleep(.3)
    s.key('z', 120); time.sleep(.8)
    wait_phase(s, (ROUTES,))
    s.screenshot('rom-routes-nanhui.ppm')
    print('routes phase', phase_of(s))

    s.key('z', 120); time.sleep(.9)
    wait_phase(s, (OVERWORLD,))
    print('map    phase', phase_of(s), 'x', st(s).get('map_x'), 'y', st(s).get('map_y'))

    def step(key):
        before = st(s)
        s.key(key, 110)
        time.sleep(.3)
        after = st(s)
        return (after.get('map_x'), after.get('map_y')) != (before.get('map_x'), before.get('map_y'))

    def sail():
        for tick in range(150):
            if phase_of(s) in (SEA_PORT, SEAWATCH):
                return True
            if phase_of(s) in (4, 6, 16):          # focus / glare / pan
                s.key('b', 110)
                time.sleep(.3)
                continue
            p = st(s)
            x, y = p.get('map_x'), p.get('map_y')
            if x is None:
                continue
            if abs(x - 9) <= 1 and abs(y - 1) <= 1 and not p.get('airborne'):
                s.key('z', 130)
                time.sleep(.5)
                if phase_of(s) in (SEA_PORT, SEAWATCH):
                    return True
            if tick % 15 == 0:
                print('   at', x, y)
            wanted = []
            if x < 8:
                wanted.append('right')
            elif x > 10:
                wanted.append('left')
            if y > 1:
                wanted += ['up', 'down']
            elif y < 1:
                wanted += ['down', 'up']
            if x < 9:
                wanted.append('right')
            elif x > 9:
                wanted.append('left')
            if not wanted:
                wanted = ['right']
            for key in wanted:
                if step(key):
                    break
            else:
                for key in ('up', 'down', 'left', 'right'):
                    if step(key):
                        break
        return False

    print('sailing:', sail(), 'phase', phase_of(s))
    if phase_of(s) == SEA_PORT:
        s.screenshot('rom-sea-port.ppm')
        print('sea port ok')
        s.key('z', 130); time.sleep(.9)
    wait_phase(s, (SEAWATCH,), 15)
    s.screenshot('rom-sea-wide.ppm')
    s.key('left', 90); time.sleep(.2)
    s.key('left', 90); time.sleep(.2)
    s.key('left', 90); time.sleep(.3)
    s.screenshot('rom-sea-pan-left.ppm')
    for _ in range(6):
        s.key('right', 90); time.sleep(.2)
    s.screenshot('rom-sea-pan-right.ppm')
    s.key('tab', 130); time.sleep(.6)
    s.screenshot('rom-sea-mono.ppm')
    print('sea    phase', phase_of(s))
finally:
    try:
        s.close()
    except Exception:
        pass
print('shots:', sorted(p.name for p in OUT.glob('rom-*.ppm')))
print('done')
