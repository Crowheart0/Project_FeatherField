from pathlib import Path

p = Path("scripts/test.py")
t = p.read_text(encoding="utf-8")
a = t.index("def test_reset_edges(")
b = t.index("def test_resource_storm(")
c = t.index("def ", t.index("def test_resource_storm(") + 10)
reset = '''def test_reset_edges(out, record):
    """RESET-01: quit to the title twice and start a new walk each time."""
    with Session(out) as s:
        s.until(lambda: "SELFTEST failures=" in s.log())
        s.until(lambda: s.stats().get("phase") == 0 and s.stats().get("ins", 0) > 100000)

        def to_field():
            s.press("ret")                          # NEW WALK
            s.until(lambda: s.state()["phase"] in (7, 11, 12), timeout=20)
            if s.state()["phase"] == 12:
                s.press("b")
                s.until(lambda: s.state()["phase"] == 7, timeout=20)
            if s.state()["phase"] == 11:            # wardrobe on a virgin profile
                s.tap_to_phase("ret", 7)
            s.tap_to_phase("z", 8)                  # the shanghai guide
            s.tap_to_phase("ret", 1)

        ok = True
        for _ in range(2):
            to_field()
            s.press("esc")
            s.until(lambda: s.state()["phase"] == 13, timeout=20)
            for _ in range(7):
                s.press("down")
            s.until(lambda: s.state()["menu_row"] == 7, timeout=20)
            s.press("z")
            s.until(lambda: s.state()["phase"] == 0, timeout=25)
            ok &= s.state()["score"] == 0 and s.stats()["fault"] == 0
        record("RESET-01", ok,
               "two quit-to-title cycles restart cleanly into a new walk",
               f"phase={s.state()['phase']} score={s.state()['score']}")


'''
storm = '''def test_resource_storm(out, record):
    """RES-01: the scheduler survives an input storm while travelling."""
    with Session(out) as s:
        s.until(lambda: "SELFTEST failures=" in s.log())
        s.until(lambda: s.stats().get("phase") == 0 and s.stats().get("ins", 0) > 100000)
        s.press("down")
        s.press("down")
        s.press("down")
        s.press("ret")                              # TEST MODE
        s.until(lambda: s.state()["phase"] == 7, timeout=25)
        if s.state()["phase"] == 12:
            s.press("b")
            s.until(lambda: s.state()["phase"] == 7)
        base = s.stats().get("loops", 0)
        for target in (4, 7):
            s.travel(target)
            for key in ("z", "x", "up", "down", "left", "right", "tab", "ret"):
                s.press(key)
            s.until(lambda: s.state()["phase"] in (1, 4, 6, 7, 16), timeout=20)
            s.press("b")
            s.press("b")
            s.until(lambda: s.state()["phase"] == 7, timeout=20)
        loops = s.stats().get("loops", 0)
        record("RES-01", loops > base and s.stats()["fault"] == 0
               and s.stats().get("kq", 0) == 0 and s.stats().get("iq", 0) == 0,
               "travelling twice with a key storm leaves no fault and keeps the queues drained",
               f"loops {base}->{loops} kq={s.stats().get('kq')} iq={s.stats().get('iq')}")


'''
p.write_text(t[:a] + reset + storm + t[c:], encoding="utf-8")
print("RESET-01 and RES-01 rewritten")
