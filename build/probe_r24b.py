"""Round 24: OLD FEN briefing page by page, belly card, boarding, sea HUD."""
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
from qemu_session import Session  # noqa: E402

OUT = ROOT / 'build' / 'romshots'


def phase(s):
    return s.stats().get('phase', -1)


def rep(tag):
    st = s.stats()
    print(tag, 'phase', st.get('phase'), 'track', st.get('track'), 'fault', st.get('fault'))


def tap(s, k, gap=.45):
    s.key(k, 20)
    time.sleep(gap)


s = Session(OUT)
try:
    s.until(lambda: phase(s) == 0 and s.stats().get('ins', 0) > 100000)
    for _ in range(3):
        tap(s, 'down')
    tap(s, 'z', .9)
    s.travel(0)
    time.sleep(.5)
    s.walk('right', 3)
    s.walk('up', 2)
    s.walk('right', 4)
    s.walk('up', 1)
    s.tap_to_phase('z', 14)
    rep('wharf')
    tap(s, 'z', 1.4)
    rep('deck')
    s.screenshot('r24-deck.ppm')
    s.tap_to_phase('z', 8)
    rep('talk p1')
    s.screenshot('r24-p1.ppm')
    tap(s, 'z')
    tap(s, 'z')
    rep('talk p3')
    s.screenshot('r24-p3-before.ppm')
    tap(s, 'right', .6)
    s.screenshot('r24-p3-after.ppm')
    for _ in range(3):
        tap(s, 'z')
    rep('p6')
    s.screenshot('r24-p6.ppm')
    tap(s, 'z', 1.4)
    rep('bell card')
    s.screenshot('r24-bell.ppm')
    tap(s, 'z', 2.0)
    rep('watch')
    s.screenshot('r24-watch.ppm')
    tap(s, 'a')
    print('scope after SELECT ->', s.stats().get('scope'))
    log = s.log()
    print('tracks', sorted({l.split('track=')[1].split()[0] for l in log.splitlines() if 'track=' in l}))
    print('faults', [l for l in log.splitlines() if 'FAULT' in l] or 'none')
finally:
    try:
        s.close()
    except Exception as exc:
        print('close note', exc)
