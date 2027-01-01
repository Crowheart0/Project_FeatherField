"""Verify in-ROM: cover theme survives ABOUT + gift card, the cover gift
chimes, and B leaves the handbook from page one."""
import re
import sys
import time

sys.path.insert(0, "scripts")
from qemu_session import Session


def ph(s):
    return s.stats().get("phase", -1)


def wait_phase(s, want, timeout=12):
    s.until(lambda: ph(s) == want, timeout=timeout)
    return ph(s)


def tap(s, k):
    s.key(k, 20)
    time.sleep(.35)


s = Session("build/romshots")
log = ""
try:
    time.sleep(2.6)
    wait_phase(s, 0)
    tap(s, "down")
    tap(s, "down")
    tap(s, "z")
    print("gift card phase", wait_phase(s, 18))
    s.screenshot("probe-gift-card.ppm")
    print("  during card:", {k: s.stats().get(k) for k in ("track", "effects", "fault")})
    tap(s, "z")
    print("about phase", wait_phase(s, 17))
    s.screenshot("probe-about.ppm")
    print("  on about:", {k: s.stats().get(k) for k in ("track", "effects")})
    tap(s, "b")
    print("cover phase", wait_phase(s, 0))
    tap(s, "up")
    tap(s, "up")
    tap(s, "z")
    print("outfitter phase", wait_phase(s, 11))
    tap(s, "b")
    print("handbook phase", wait_phase(s, 12))
    s.screenshot("probe-handbook.ppm")
    tap(s, "b")
    print("after leave phase", wait_phase(s, 7))
    s.screenshot("probe-after-leave.ppm")
    log = s.log()
finally:
    try:
        s.close()
    except Exception as exc:
        print("close note:", exc)

lines = [l for l in log.splitlines() if "track=" in l or "FAULT" in l]
tracks = [re.search(r"track=(\d+)", l).group(1) for l in lines if "track=" in l]
effects = [int(re.search(r"effects=(\d+)", l).group(1)) for l in log.splitlines() if "effects=" in l]
print("tracks seen:", sorted(set(tracks)))
print("effects first/last:", effects[:1], effects[-1:])
print("faults:", [l for l in lines if "FAULT" in l])
