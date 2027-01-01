import sys
import time

sys.path.insert(0, "scripts")
from qemu_session import Session

s = Session("build/romshots")
try:
    time.sleep(2.5)
    print("boot", s.stats().get("phase"))
    for i in range(2):
        s.key("down", 20)
        time.sleep(.35)
    s.screenshot("probe-row.ppm")
    print("row shot taken", s.stats().get("phase"))
    log = s.log()
finally:
    try:
        s.close()
    except Exception as exc:
        print("close note:", exc)
