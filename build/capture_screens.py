"""Capture the real ROM's start menu, About page and Test mode screens.

Scratch tool (not part of the build): boots the built ROM through the project's
own QMP session, presses only the keys needed to visit each screen and saves
PPM grabs into build/romshots/.
"""
import sys, time
from pathlib import Path

ROOT = Path('/mnt/d/files/OS/final/524030910003_王练文_Project/524030910003_王练文_Project')
sys.path.insert(0, str(ROOT / 'scripts'))
from qemu_session import Session

TITLE, OVERWORLD, ROUTES, ABOUT = 0, 7, 10, 17

out = ROOT / 'build' / 'romshots'
out.mkdir(parents=True, exist_ok=True)
s = Session(out)


def st():
    try:
        return s.state()
    except Exception:
        return {}


def phase():
    return st().get('phase', -1)


def step(key, want=None, wait=.55):
    if key:
        s.key(key, 120)
    time.sleep(wait)
    got = phase()
    if want is not None and got != want:
        raise SystemExit(f'{key!r}: phase {got}, wanted {want}')
    return got


try:
    s.until(lambda: phase() == TITLE)
    time.sleep(1.2)
    p = st()
    print('title  phase', p['phase'])
    s.screenshot('rom-title.ppm')

    step('down'); step('down'); step(None, TITLE)
    s.screenshot('rom-title-about.ppm')
    step('z', ABOUT)
    time.sleep(.4)
    s.screenshot('rom-about.ppm')

    step('x', TITLE)
    step('down', TITLE)
    step('z', ROUTES)
    time.sleep(.4)
    s.screenshot('rom-test-routes.ppm')
    p = st()
    print('routes assist', p['assist'], 'cursor', p['route_cursor'],
          'book', p['map_book'], 'unlocked', p['unlocked'])
    for _ in range(9):
        s.key('right', 90); time.sleep(.12)
    time.sleep(.4)
    s.screenshot('rom-test-routes-far.ppm')
    step('z', OVERWORLD)
    time.sleep(.8)
    p = st()
    print('map    phase', p['phase'], 'assist', p['assist'], 'region', p['region'],
          'map_book', p['map_book'], 'unlocked', p['unlocked'])
    s.screenshot('rom-test-map.ppm')
finally:
    try:
        s.close()
    except Exception:
        pass
print('done')
