"""Round 32: reproduce the F9 restore step of REGION-AUDIO in isolation."""
import sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
from qemu_session import Session  # noqa: E402

OUT = ROOT / 'build' / 'romshots'


def st(s):
    s_ = s.stats(); g = s.state()
    return (s_.get('phase'), g.get('map_book'), g.get('assist'), g.get('region'), s_.get('track'), s_.get('playing'))


s = Session(OUT)
try:
    s.until(lambda: s.stats().get('phase') == 0 and s.stats().get('ins', 0) > 50000)
    print('boot', st(s), flush=True)
    # open badges -> cheat -> back
    for _ in range(6):
        s.key('kp_enter', 90); time.sleep(1.0)
        if s.stats().get('phase') == 9:
            break
    print('badges', st(s), flush=True)
    for k in ['up', 'up', 'down', 'down', 'left', 'left', 'right', 'right', 'a', 'a', 'b', 'b']:
        s.key(k, 60); time.sleep(.25)
    print('cheat', st(s), flush=True)
    s.tap_to_phase('x', 7)
    s.travel(3)
    print('at map3', st(s), flush=True)
    n = s.log().count('EVENT SNAPSHOT SAVED')
    s.key('f5', 100); time.sleep(1.2)
    print('f5 done', st(s), s.log().count('EVENT SNAPSHOT SAVED'), flush=True)
    s.key('p', 120); time.sleep(1.2)
    print('muted', st(s), flush=True)
    s.key('f9', 120); time.sleep(2.0)
    print('after f9', st(s), flush=True)
    s.travel(9)
    print('at map9', st(s), flush=True)
    s.key('f9', 120); time.sleep(2.0)
    print('restore from map9', st(s), flush=True)
finally:
    try:
        s.close()
    except Exception as exc:
        print('close note', exc)
