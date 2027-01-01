from pathlib import Path

p = Path("build/patch_events.py")
t = p.read_text(encoding="utf-8")
old = '''    ("#define SEA_SESSION_TICKS 900u",
     "#define SEA_SESSION_TICKS 900u\\n"
     "#define SEA_EVENT_AT 420u      /* the crossing always shows one thing */\\n"
     "#define SEA_EVENT_TICKS 240u"),'''
new = '''    ("SEA_PAN_STEP=6, FINALE_TICKS=260 };",
     "SEA_PAN_STEP=6, SEA_EVENT_AT=420, SEA_EVENT_TICKS=240, FINALE_TICKS=260 };"),'''
assert old in t
p.write_text(t.replace(old, new, 1), encoding="utf-8")
print("enum anchor fixed")
