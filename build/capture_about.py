"""Quick ROM shots: About page and the route book's Nanhui row."""
import re
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
from qemu_session import Session  # noqa: E402

TITLE, OVERWORLD, ROUTES, ABOUT = 0, 7, 10, 17
OUT = ROOT / 'build' / 'romshots'


def phase_of(s):
    found = re.findall(r'phase=(\d+)', s.log())
    return int(found[-1]) if found else -1


def wait_phase(s, wanted, timeout=15):
    deadline = time.time() + timeout
    while time.time() < deadline:
        if phase_of(s) in wanted:
            return phase_of(s)
        time.sleep(.25)
    raise AssertionError(('phase', phase_of(s), 'wanted', wanted))


s = Session(OUT)
try:
    wait_phase(s, (TITLE,), 25)
    s.key('down', 120); time.sleep(.3)
    s.key('down', 120); time.sleep(.3)
    s.key('z', 120); time.sleep(.7)
    wait_phase(s, (ABOUT,))
    s.screenshot('rom-about.ppm')
    print('about', phase_of(s))
    s.key('x', 120); time.sleep(.5)
    wait_phase(s, (TITLE,))
    s.key('down', 120); time.sleep(.3)
    s.key('z', 120); time.sleep(.9)
    wait_phase(s, (ROUTES,))
    s.screenshot('rom-routes-nanhui.ppm')
    print('routes', phase_of(s))
finally:
    try:
        s.close()
    except Exception:
        pass
print('done')
