import sys, time
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from qemu_session import Session  # noqa: E402

OUT = ROOT / "build" / "guideprobe"
with Session(OUT) as s:
    s.until(lambda: "SELFTEST failures=" in s.log())
    s.until(lambda: s.stats().get("phase") == 0 and s.stats().get("ins", 0) > 100000)
    s.tap_to_phase("ret", 7)              # NEW WALK -> wardrobe -> map
    print("map", s.state()["map_x"], s.state()["map_y"])
    for step in ("left", "left", "left"):
        try:
            s.walk(step)
        except Exception as exc:
            print("walk failed", step, exc)
            break
    print("stood", s.state()["map_x"], s.state()["map_y"])
    for i in range(5):
        s.press("ret"); time.sleep(0.9)
        p = s.state()["phase"]
        print("open", i, "->", p)
        if p != 12:
            break
        s.press("b"); time.sleep(0.9)
        print("  close ->", s.state()["phase"])
