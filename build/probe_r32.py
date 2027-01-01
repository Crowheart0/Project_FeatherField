"""Round 32: find the wait that hangs the badge/assist block."""
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
from qemu_session import Session  # noqa: E402

out = ROOT / 'build' / 'r32'
out.mkdir(parents=True, exist_ok=True)


def ph(s):
    return s.state()['phase']


s = Session(out)
try:
    s.until(lambda: 'SELFTEST failures=' in s.log())
    s.until(lambda: ph(s) == 0 and s.stats().get('ins', 0) > 100000)
    print('title', ph(s), flush=True)
    s.tap_to_phase('ret', 1); print('play', ph(s), flush=True)
    s.tap_to_phase('tab', 3); print('atlas?', ph(s), flush=True)
    s.tap_to_phase('x', 7); print('map', ph(s), flush=True)
    s.key('ret', 90); time.sleep(.6)
    print('after ret', ph(s), 'tut', s.state().get('tutorial_seen'), flush=True)
    for _ in range(3):
        if ph(s) == 9:
            break
        if ph(s) == 12:
            s.key('b', 90); time.sleep(.8)
            print('left tutorial', ph(s), flush=True)
        s.key('ret', 90); time.sleep(.6)
        print('retry ret', ph(s), flush=True)
    print('badges phase', ph(s), 'badges', s.state().get('badges'), flush=True)
    s.key('b', 90); time.sleep(.6); print('back', ph(s), flush=True)
    # assist sequence
    for key in ['up', 'up', 'down', 'down', 'left', 'left', 'right', 'right', 'a', 'a', 'b', 'b']:
        s.press(key)
    st = s.state()
    print('assist', st.get('assist'), 'phase', ph(s), 'map', st.get('map_book'), flush=True)
    # travel like the suite does
    s.tap_to_phase('x', 10); print('routes', ph(s), flush=True)
    s.travel(1); print('travelled', ph(s), s.state().get('map_book'), flush=True)
finally:
    try:
        s.close()
    except Exception as exc:  # noqa: BLE001
        print('close note', exc)
