from pathlib import Path

p = Path("scripts/test.py")
t = p.read_text(encoding="utf-8")
a = '''        s.press("ret")                              # TEST MODE opens the map
        s.until(lambda: s.state()["phase"] in (7, 12), timeout=25)
        if s.state()["phase"] == 12:
            s.press("b")
            s.until(lambda: s.state()["phase"] == 7)'''
b = '''        s.press("ret")                              # TEST MODE opens the route book
        s.until(lambda: s.state()["phase"] in (7, 10, 12), timeout=25)
        if s.state()["phase"] == 12:
            s.press("b")
            s.until(lambda: s.state()["phase"] == 7)
        if s.state()["phase"] == 10:                # leaving the book lands on the map
            s.press("x")
            s.until(lambda: s.state()["phase"] == 7, timeout=20)'''
assert a in t
p.write_text(t.replace(a, b, 1), encoding="utf-8")
print("RES-01 accepts the route book")
