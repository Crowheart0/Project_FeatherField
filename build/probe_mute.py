"""Round 32c: mute across snapshot restore (the suite's AUDIO-02 prelude)."""
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
from qemu_session import Session  # noqa: E402

out = ROOT / 'build' / 'r32'


def st(s):
    d = s.stats()
    return {k: d.get(k) for k in ('playing', 'track', 'trackpos', 'switches')}


s = Session(out)
try:
    s.until(lambda: 'SELFTEST failures=' in s.log())
    s.until(lambda: s.stats().get('ins', 0) > 100000)
    s.start_field()
    print('field', st(s), 'map', s.state()['map_book'], flush=True)
    s.travel(3)
    print('map3', st(s), s.state()['map_book'], flush=True)
    s.key('f5', 100)
    time.sleep(.5)
    print('saved', st(s), flush=True)
    s.key('p', 120)
    time.sleep(1.0)
    print('muted', st(s), flush=True)
    s.key('f9', 120)
    for i in range(6):
        time.sleep(.5)
        print('after f9', i, st(s), 'map', s.state()['map_book'], flush=True)
finally:
    try:
        s.close()
    except Exception as exc:  # noqa: BLE001
        print('close note', exc)
