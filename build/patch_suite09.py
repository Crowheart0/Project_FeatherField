from pathlib import Path

p = Path("scripts/test.py")
t = p.read_text(encoding="utf-8")
start = t.index("def test_guide_edges(out, record):")
end = t.index("def test_reset_edges(out, record):")
new = '''def test_guide_edges(out, record):
    """GUIDE-02: the handbook opens and closes five times in a row."""
    with Session(out) as s:
        s.until(lambda: "SELFTEST failures=" in s.log())
        s.until(lambda: s.stats().get("phase") == 0 and s.stats().get("ins", 0) > 100000)

        def press(key):
            s.press(key)
            time.sleep(.55)

        def probe_open():
            """A on the map: 12 = handbook, anything else is cancelled."""
            press("z")
            phase = s.state()["phase"]
            if phase == 12:
                return phase
            if phase != 7:
                press("b")
            return None

        s.tap_to_phase("ret", 7)                    # NEW WALK -> wardrobe -> map
        if s.state()["phase"] == 11:
            s.tap_to_phase("ret", 7)
        spot = None
        for steps in (("right", "up"), ("up", "right"), ("left", "up"),
                      ("right", "right"), ("up", "up")):
            for step in steps:
                try:
                    s.walk(step)
                except AssertionError:
                    break
            if probe_open() == 12:
                spot = (s.state()["map_x"], s.state()["map_y"])
                press("b")
                s.until(lambda: s.state()["phase"] == 7)
                break
        cycles = 0
        if spot is not None:
            for _ in range(5):
                if probe_open() != 12:
                    break
                if s.state()["phase"] == 12:
                    press("b")
                    if s.state()["phase"] != 7:
                        break
                    cycles += 1
        record("GUIDE-02", cycles == 5 and spot is not None and s.stats()["fault"] == 0,
               "on a clear map tile, opening and closing the handbook five times stays fault-free",
               f"spot={spot} cycles={cycles}")


'''
p.write_text(t[:start] + new + t[end:], encoding="utf-8")
print("GUIDE-02 rewritten around a clear tile")
