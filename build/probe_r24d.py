"""Round 24: capture the reply page (3/6) exactly."""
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
    print('deck', ph(s))
    for attempt in range(3):
        s.key('z', 20); time.sleep(.9)
        if ph(s) == 8:
            break
    print('dialog', ph(s))
    s.key('z', 20); time.sleep(.9)   # page 2
    s.key('z', 20); time.sleep(.9)   # page 3 = reply
    print('page', ph(s))
    s.screenshot('r24-reply-a.ppm')
    s.key('right', 20); time.sleep(.8)
    s.screenshot('r24-reply-b.ppm')
    s.key('left', 20); time.sleep(.8)
    s.screenshot('r24-reply-c.ppm')
finally:
    try:
        s.close()
    except Exception as exc:
        print('close note', exc)
