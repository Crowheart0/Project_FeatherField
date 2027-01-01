"""Round 24: OLD FEN's briefing, bell, sprite, sea HUD and sea track."""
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


s = Session(OUT)
try:
    s.until(lambda: phase(s) == 0 and s.stats().get('ins', 0) > 100000)
    s.key('down', 20); time.sleep(.35)
    s.key('down', 20); time.sleep(.35)
    s.key('down', 20); time.sleep(.35)
    s.key('z', 20); time.sleep(.8)
    print('routes phase', phase(s))
    s.travel(0); time.sleep(.5)
    s.walk('right', 3)
    s.walk('up', 2)
    s.walk('right', 4)
    s.walk('up', 1)
    s.tap_to_phase('z', 14); time.sleep(.5)
    rep('wharf')
    s.screenshot('r24-wharf.ppm')
    s.key('z', 20); time.sleep(1.2)
    rep('deck')
    s.screenshot('r24-deck.ppm')
    s.key('z', 20); time.sleep(.8)
    rep('talk page1')
    s.screenshot('r24-talk1.ppm')
    s.key('z', 20); time.sleep(.4)
    s.key('z', 20); time.sleep(.6)
    rep('talk page3')
    before = s.state().get('sea_route')
    s.key('right', 20); time.sleep(.5)
    after = s.state().get('sea_route')
    print('route toggle', before, '->', after)
    s.screenshot('r24-talk3.ppm')
    for _ in range(4):
        s.key('z', 20); time.sleep(.4)
    rep('last page')
    s.screenshot('r24-last.ppm')
    s.key('z', 20); time.sleep(1.0)
    rep('bell card')
    s.screenshot('r24-bell.ppm')
    s.key('z', 20); time.sleep(1.6)
    rep('after card')
    s.screenshot('r24-watch.ppm')
    scope0 = s.state().get('scope')
    s.key('a', 20); time.sleep(.5)
    print('scope after SELECT', scope0, '->', s.state().get('scope'))
    log = s.log()
    tracks = sorted({l.split('track=')[1].split()[0] for l in log.splitlines() if 'track=' in l})
    print('tracks seen', tracks)
    print('faults', [l for l in log.splitlines() if 'FAULT' in l] or 'none')
finally:
    try:
        s.close()
    except Exception as exc:
        print('close note', exc)
