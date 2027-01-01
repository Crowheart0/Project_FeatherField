"""Round 32: badges page is opened with START, with a handbook fallback."""
from pathlib import Path

p = Path("scripts/test.py")
t = p.read_text(encoding="utf-8")

old = """    s.tap_to_phase('ret',9)
    sequence=['up','up','down','down','left','left','right','right','a','a','b','b']"""
new = """    # START opens the badge page; if the handbook intercepted the key, leave it and retry.
    for _ in range(6):
        if s.state()['phase']==9:break
        if s.state()['phase']==12:s.key('b',90);time.sleep(.4);continue
        s.key('kp_enter',90);time.sleep(.4)
    else:raise AssertionError(('badges page',s.state()['phase']))
    sequence=['up','up','down','down','left','left','right','right','a','a','b','b']"""
assert old in t
p.write_text(t.replace(old, new, 1), encoding="utf-8")
print("badges navigation patched")
