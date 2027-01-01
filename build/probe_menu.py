import sys, time
from pathlib import Path
ROOT = Path('/mnt/d/files/OS/final/524030910003_王练文_Project/524030910003_王练文_Project')
sys.path.insert(0, str(ROOT / 'scripts'))
from qemu_session import Session
out = ROOT / 'build' / 'romshots'
s = Session(out)
try:
    s.until(lambda: True, timeout=1)
    time.sleep(3.0)
    s.screenshot('probe-0.ppm')
    for i in (1, 2, 3):
        s.key('down', 90); time.sleep(.8)
        s.screenshot(f'probe-{i}.ppm')
finally:
    s.close()
print('ok')
