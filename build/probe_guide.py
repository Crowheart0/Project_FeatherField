import sys, time
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from qemu_session import Session  # noqa: E402

OUT = ROOT / "build" / "guideprobe"
with Session(OUT) as s:
    s.until(lambda: "SELFTEST failures=" in s.log())
    s.until(lambda: s.stats().get("phase") == 0 and s.stats().get("ins", 0) > 100000)
    print("start phase", s.state()["phase"])
    s.press("ret"); time.sleep(1.2)
    print("after NEW WALK phase", s.state()["phase"], "tut", s.state()["tutorial_page"])
    for i in range(3):
        s.press("ret"); time.sleep(1.0)
        st = s.state()
        print("press", i, "phase", st["phase"], "talk", st["guide_step"], "reply", st["reply"])
        if st["phase"] != 7:
            s.press("b"); time.sleep(0.8)
            print("  after b phase", s.state()["phase"])
