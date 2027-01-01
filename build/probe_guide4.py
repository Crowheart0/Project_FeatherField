import sys, time
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from qemu_session import Session  # noqa: E402

OUT = ROOT / "build" / "guideprobe"
with Session(OUT) as s:
    s.until(lambda: "SELFTEST failures=" in s.log())
    s.until(lambda: s.stats().get("phase") == 0 and s.stats().get("ins", 0) > 100000)
    s.tap_to_phase("ret", 7)
    for step in ("right", "right"):
        try:
            s.walk(step)
        except Exception as exc:
            print("blocked", step)
            break
    print("stood", s.state()["map_x"], s.state()["map_y"])
    for i in range(5):
        s.press("z"); time.sleep(0.9)
        p = s.state()["phase"]
        if p != 12:
            print("open", i, "->", p, "FAIL"); break
        s.press("b"); time.sleep(0.9)
        if s.state()["phase"] != 7:
            print("close", i, "->", s.state()["phase"], "FAIL"); break
        print("cycle", i, "ok")
    print("fault", s.stats()["fault"])
