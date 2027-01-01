from pathlib import Path

p = Path("scripts/test.py")
t = p.read_text(encoding="utf-8")
start = t.index("def test_guide_edges(out, record):")
end = t.index("def test_reset_edges(out, record):")
new = '''def test_guide_edges(out, record):
    """GUIDE-02: the handbook reads once, then the badge page toggles cleanly."""
    with Session(out) as s:
        s.until(lambda: "SELFTEST failures=" in s.log())
        s.until(lambda: s.stats().get("phase") == 0 and s.stats().get("ins", 0) > 100000)
        s.tap_to_phase("ret", 7)
        if s.state()["phase"] == 12:                 # first walk auto-opens the handbook
            s.press("b")
            s.until(lambda: s.state()["phase"] == 7)
        cycles = 0
        for _ in range(5):
            s.press("ret")                           # GBA START on the map -> badge page
            time.sleep(.6)
            if s.state()["phase"] != 9:
                break
            s.press("b")
            time.sleep(.5)
            if s.state()["phase"] != 7:
                break
            cycles += 1
        record("GUIDE-02", cycles == 5 and s.stats()["fault"] == 0,
               "the badge page opens and closes five times in a row without a fault",
               f"cycles={cycles} phase={s.state()['phase']}")


'''
p.write_text(t[:start] + new + t[end:], encoding="utf-8")
print("GUIDE-02 now toggles the badge page")
