"""Probe: sail to the open sea, talk to the boatman, board the run."""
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
    s.press('z')
    s.until(lambda: s.state()['map_book'] == 12)
    time.sleep(.4)
    s.tap_to_phase('z', 8)
    time.sleep(.6)
    s.screenshot('probe-deck-talk.ppm')
    st = s.state()
    print('talk region', st['region'], 'map_book', st['map_book'], 'phase', st['phase'])
    s.key('left', 90)                  # pick open water: keen face
    time.sleep(.5)
    s.screenshot('probe-deck-keen.ppm')
    s.press('z')                       # A: board the run
    s.until(lambda: s.state()['phase'] == 15)
    time.sleep(.8)
    s.screenshot('probe-deck-run.ppm')
    print('run phase', s.state()['phase'])
    log = s.log()
    tracks = sorted({w for w in log.split() if w.startswith('track=')})
    fx = [w for w in log.split() if w.startswith('effects=')]
    print('tracks', tracks, 'effects last', fx[-1])
    print('faults', [l for l in log.splitlines() if 'FAULT' in l][:2])
finally:
    s.close()
print('DONE')
