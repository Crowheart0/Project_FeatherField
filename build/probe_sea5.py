"""Probe: OLD FEN's two waters - toggle the wharf choice and sail."""
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
from qemu_session import Session  # noqa: E402

OUT = ROOT / 'build' / 'romshots'

s = Session(OUT)
try:
    s.until(lambda: s.stats().get('phase') == 0 and s.stats().get('ins', 0) > 100000)
    s.key('down', 110); s.key('down', 110); s.key('down', 110)
    s.key('z', 110)
    time.sleep(.8)
    s.travel(0)
    time.sleep(.4)
    s.walk('right', 3)
    s.walk('up', 2)
    s.walk('right', 4)
    s.walk('up', 1)
    s.tap_to_phase('z', 14)
    time.sleep(.5)
    s.screenshot('wharf-inner.ppm')
    st = s.stats()
    print('at wharf, phase', st.get('phase'), 'route', s.state().get('sea_route'))
    s.press('left')
    time.sleep(.6)
    print('after LEFT, route', s.state().get('sea_route'))
    s.screenshot('wharf-open.ppm')
    s.press('a')
    time.sleep(1.6)
    print('after A, phase', s.stats().get('phase'))
    s.screenshot('wharf-sail.ppm')
    log = s.log()
    fault = [l for l in log.splitlines() if 'FAULT' in l]
    print('fault lines:', fault if fault else 'none')
    print('tail:', [l for l in log.splitlines() if l.strip()][-3:])
finally:
    try:
        s.close()
    except Exception:
        pass
