from pathlib import Path

p = Path("scripts/test.py")
t = p.read_text(encoding="utf-8")
a = '            s.press("kp_enter")\n            _wait_phase(s, 12)'
b = '            s.press("ret")\n            _wait_phase(s, 12)'
assert a in t, "anchor missing"
p.write_text(t.replace(a, b, 1), encoding="utf-8")
print("handbook key fixed to Enter (=GBA A)")
