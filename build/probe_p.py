"""Round 32b: does host P still mute the kernel music?"""
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
from qemu_session import Session  # noqa: E402

out = ROOT / 'build' / 'r32'
s = Session(out)
try:
    s.until(lambda: 'SELFTEST failures=' in s.log())
    s.until(lambda: s.stats().get('ins', 0) > 100000)
    print('playing before', s.stats().get('playing'), flush=True)
    s.key('p', 120)
    time.sleep(1.2)
    print('playing after p', s.stats().get('playing'), flush=True)
    s.key('p', 120)
    time.sleep(1.2)
    print('playing after p2', s.stats().get('playing'), flush=True)
    print('music events', s.log().count('EVENT MUSIC'), flush=True)
finally:
    try:
        s.close()
    except Exception as exc:  # noqa: BLE001
        print('close note', exc)
