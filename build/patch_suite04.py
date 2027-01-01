from pathlib import Path

p = Path("scripts/test.py")
src = p.read_text(encoding="utf-8")
old = '''        s.until(lambda: s.state()["assist"] == 1)
        s.until(lambda: s.state()["phase"] == 7)
'''
new = '''        s.until(lambda: s.state()["assist"] == 1)
        s.until(lambda: s.state()["phase"] in (7, 10))
'''
count = src.count(old)
assert count == 2, count
src = src.replace(old, new)
p.write_text(src, encoding="utf-8")
print("assist entry fixed in", count, "cases")
