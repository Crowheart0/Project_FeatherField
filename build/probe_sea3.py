"""Probe: follow check_voyage's exact sea route and capture the seawatch screen."""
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
    s.screenshot('probe-port.ppm')
    s.press('z')
    s.until(lambda: s.state()['map_book'] == 12)
    time.sleep(.4)
    s.tap_to_phase('z', 8)
    s.tap_to_phase('ret', 15)
    s.until(lambda: s.state()['phase'] == 15)
    time.sleep(1.2)
    s.screenshot('probe-seawatch.ppm')
    time.sleep(1.2)
    s.screenshot('probe-seawatch2.ppm')
    log = s.log()
    print('--- fault ---')
    for line in log.splitlines():
        if 'FAULT' in line or ' fault=1' in line:
            print(line)
    print('--- tail ---')
    for line in [l for l in log.splitlines() if l.strip()][-4:]:
        print(line)
finally:
    try:
        s.close()
    except Exception:
        pass
