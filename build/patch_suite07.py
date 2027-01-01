from pathlib import Path

p = Path("scripts/test.py")
t = p.read_text(encoding="utf-8")
old = '''        s.until(lambda: s.stats().get("phase") == 0 and s.stats().get("ins", 0) > 100000)
        s.start_field()
        cycles = 0
'''
new = '''        s.until(lambda: s.stats().get("phase") == 0 and s.stats().get("ins", 0) > 100000)
        s.press("ret")                      # NEW WALK lands on the walk map
        s.until(lambda: s.state()["phase"] in (7, 12))
        if s.state()["phase"] == 12:        # first visit opens the handbook itself
            s.press("b")
            s.until(lambda: s.state()["phase"] == 7)
        cycles = 0
'''
assert old in t, "anchor missing"
p.write_text(t.replace(old, new, 1), encoding="utf-8")
print("guide case starts on the map")
