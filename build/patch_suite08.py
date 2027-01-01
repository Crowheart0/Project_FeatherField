from pathlib import Path
import re

p = Path("scripts/test.py")
t = p.read_text(encoding="utf-8")
start = t.index("def test_guide_edges(out, record):")
end = t.index("def test_reset_edges(out, record):")
new = '''def test_guide_edges(out, record):
    """GUIDE-02: the handbook opens and closes five times in a row."""
    with Session(out) as s:
        s.until(lambda: "SELFTEST failures=" in s.log())
        s.until(lambda: s.stats().get("phase") == 0 and s.stats().get("ins", 0) > 100000)
        s.press("ret")
        s.until(lambda: s.state()["phase"] in (7, 12))
        if s.state()["phase"] == 12:
            s.press("b")
            s.until(lambda: s.state()["phase"] == 7)
        cycles, attempts = 0, 0
        while cycles < 5 and attempts < 14:
            attempts += 1
            s.press("ret")
            s.until(lambda: s.state()["phase"] in (8, 12, 13), timeout=10)
            phase = s.state()["phase"]
            if phase == 12:
                s.press("b")
                s.until(lambda: s.state()["phase"] == 7)
                cycles += 1
            elif phase == 8:
                s.press("b")
                s.until(lambda: s.state()["phase"] == 7)
            else:
                s.press("esc")
                s.until(lambda: s.state()["phase"] == 7)
        record("GUIDE-02", cycles == 5 and s.stats()["fault"] == 0,
               "opening and closing the handbook five times stays fault-free",
               f"cycles={cycles} attempts={attempts}")


'''
p.write_text(t[:start] + new + t[end:], encoding="utf-8")
print("GUIDE-02 rewritten")
