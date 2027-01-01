"""Round 24: OLD FEN on the deck - talk, reply toggle, gift, sail."""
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
    print('routes', ph(s))
    s.travel(0); time.sleep(.6)
    s.walk('right', 3); s.walk('up', 2); s.walk('right', 4); s.walk('up', 1)
    s.key('z', 20); time.sleep(1.2)
    print('after dock z', ph(s))
    if ph(s) == 14:
        s.key('z', 20); time.sleep(1.4)
    print('deck', ph(s), 'map', s.stats().get('map'))
    s.screenshot('r24-deck.ppm')
    for i in range(4):
        if ph(s) == 8:
            break
        s.key('z', 20); time.sleep(.9)
        print('try z', i, 'phase', ph(s))
    s.screenshot('r24-p1.ppm')
    print('p1 phase', ph(s))
    for step in range(1, 8):
        s.key('z', 20); time.sleep(.7)
        p = ph(s)
        print('advance', step, 'phase', p)
        if step == 2:
            s.screenshot('r24-p3-before.ppm')
            s.key('right', 20); time.sleep(.7)
            s.screenshot('r24-p3-after.ppm')
        if p >= 15:
            break
    s.screenshot('r24-last.ppm')
    print('before sail phase', ph(s))
    s.key('z', 20); time.sleep(1.2)
    print('card?', ph(s))
    s.screenshot('r24-bell.ppm')
    s.key('z', 20); time.sleep(2.2)
    print('after card', ph(s))
    s.screenshot('r24-watch.ppm')
    s.key('a', 20); time.sleep(.8)
    print('after select', ph(s))
    s.screenshot('r24-watch2.ppm')
    log = s.log()
    print('tracks', sorted({l.split('track=')[1].split()[0] for l in log.splitlines() if 'track=' in l}))
    print('faults', [l for l in log.splitlines() if 'FAULT' in l] or 'none')
finally:
    try:
        s.close()
    except Exception as exc:
        print('close note', exc)
