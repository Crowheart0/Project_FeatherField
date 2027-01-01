import sys
import time

sys.path.insert(0, "scripts")
from qemu_session import Session

s = Session("build/romshots")
try:
    for t in (1.0, 2.0, 3.0, 4.5):
        time.sleep(1.0)
        st = s.stats()
        print("t=%.1f" % t, {k: st.get(k) for k in ("phase", "frames", "ins", "effects", "track", "fault")})
    s.screenshot("probe-boot.ppm")
    s.key("down", 90)
    time.sleep(.6)
    print("after down", s.stats().get("phase"), s.stats().get("frames"))
    s.key("z", 120)
    for _ in range(6):
        time.sleep(.5)
        st = s.stats()
        print("after z", st.get("phase"), st.get("frames"))
    s.screenshot("probe-after-z.ppm")
    print(s.log()[-600:])
finally:
    try:
        s.close()
    except Exception as exc:
        print("close note:", exc)
