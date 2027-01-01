from pathlib import Path

p = Path("scripts/test.py")
t = p.read_text(encoding="utf-8")
a = t.index("        pos_quiet = s.stats().get(\"trackpos\", 0)")
b = t.index("def test_track_edges(")
new = '''        record("AUDIO-05", muted < 5 and loud > 200 and s.stats()["playing"] == 1
               and s.stats()["fault"] == 0,
               "a muted window records silence and unmuting restores audible music",
               f"rms muted={muted:.1f} loud={loud:.1f}; playing back at 1")


'''
p.write_text(t[:a] + new + t[b:], encoding="utf-8")
print("AUDIO-05 keeps the RMS evidence")
