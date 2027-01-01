from pathlib import Path

p = Path("scripts/test.py")
t = p.read_text(encoding="utf-8")
a = t.index("def test_resource_storm(")
c = t.index("def ", a + 10)
storm = '''def test_resource_storm(out, record):
    """RES-01: the scheduler survives an input storm while travelling."""
    with Session(out) as s:
        s.until(lambda: "SELFTEST failures=" in s.log())
        s.until(lambda: s.stats().get("phase") == 0 and s.stats().get("ins", 0) > 100000)
        for _ in range(3):
            s.press("down")
        s.press("ret")                              # TEST MODE opens the map
        s.until(lambda: s.state()["phase"] in (7, 12), timeout=25)
        if s.state()["phase"] == 12:
            s.press("b")
            s.until(lambda: s.state()["phase"] == 7)

        def back_to_map():
            for _ in range(6):
                if s.state()["phase"] == 7:
                    return True
                s.press("b")
                time.sleep(.35)
            return s.state()["phase"] == 7

        base = s.stats().get("loops", 0)
        for target in (4, 7):
            s.travel(target)
            for key in ("up", "down", "left", "right", "z", "ret"):
                s.press(key)
            time.sleep(.4)
            back_to_map()
        loops = s.stats().get("loops", 0)
        record("RES-01", loops > base and s.stats()["fault"] == 0
               and s.stats().get("kq", 0) == 0 and s.stats().get("iq", 0) == 0,
               "travelling twice with a key storm leaves no fault and drains both queues",
               f"loops {base}->{loops} kq={s.stats().get('kq')} iq={s.stats().get('iq')} "
               f"phase={s.state()['phase']}")


'''
p.write_text(t[:a] + storm + t[c:], encoding="utf-8")
print("RES-01 simplified")
