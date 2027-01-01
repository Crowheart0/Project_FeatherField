"""Round 24: page-by-page capture of OLD FEN's briefing."""
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
from qemu_session import Session  # noqa: E402

OUT = ROOT / 'build' / 'romshots'


def ph(s):
    return s.stats().get('phase', -1)


s = Session(OUT)
try:
    s.until(lambda: ph(s) == 0 and s.stats().get('ins', 0) > 100000)
    for _ in range(3):
        s.key('down', 20); time.sleep(.4)
    s.key('z', 20); time.sleep(1.0)
    s.travel(0); time.sleep(.6)
    s.walk('right', 3); s.walk('up', 2); s.walk('right', 4); s.walk('up', 1)
    s.key('z', 20); time.sleep(1.4)
    if ph(s) == 14:
        s.key('z', 20); time.sleep(1.4)
    for _ in range(3):
        s.key('z', 20); time.sleep(.9)
        if ph(s) == 8:
            break
    for page in range(6):
        s.key('z', 20); time.sleep(1.1)
        s.screenshot('r24-page%d.ppm' % (page + 2))
        if page == 2:
            s.key('right', 20); time.sleep(.9)
            s.screenshot('r24-page4-top.ppm')
    print('done at', ph(s))
finally:
    try:
        s.close()
    except Exception as exc:
        print('close note', exc)
