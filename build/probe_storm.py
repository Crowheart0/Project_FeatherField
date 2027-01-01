import sys, time
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from qemu_session import Session  # noqa: E402

OUT = ROOT / "build" / "stormprobe"
with Session(OUT) as s:
    s.until(lambda: "SELFTEST failures=" in s.log())
    s.until(lambda: s.stats().get("phase") == 0 and s.stats().get("ins", 0) > 100000)
    for _ in range(3):
        s.press("down")
    print("row", s.state()["menu_row"])
    s.press("ret")
    time.sleep(1.5)
    print("after test mode", s.state()["phase"], "assist", s.state()["assist"])
    if s.state()["phase"] == 12:
        s.press("b"); time.sleep(1.0)
        print("closed handbook", s.state()["phase"])
    try:
        s.travel(4)
        time.sleep(1.0)
        print("travelled", s.state()["phase"], s.state()["map_book"], "fault", s.stats()["fault"])
    except Exception as exc:
        print("travel failed", type(exc).__name__, str(exc)[:200])
        print("state", s.state()["phase"], s.stats().get("fault"))
