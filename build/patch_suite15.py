from pathlib import Path

p = Path("scripts/test.py")
t = p.read_text(encoding="utf-8")
a = '''        before = s.stats().get("effects", 0)
        s.press("esc")                              # pause plays the page effect
        s.until(lambda: s.state()["phase"] == 13)
        effects = s.stats().get("effects", 0)
        s.press("esc")
        s.until(lambda: s.state()["phase"] == 1)
        record("AUDIO-05", muted < 5 and loud > 200 and effects > before
               and s.stats()["fault"] == 0,
               "a muted window is silent, unmuting restores the music and UI effects still fire",
               f"rms muted={muted:.1f} loud={loud:.1f}; effects={before}->{effects}")'''
b = '''        pos_quiet = s.stats().get("trackpos", 0)
        s.key("p", 120)
        s.until(lambda: s.stats()["playing"] == 0)
        time.sleep(0.8)
        pos_quiet2 = s.stats().get("trackpos", 0)
        s.key("p", 120)
        s.until(lambda: s.stats()["playing"] == 1)
        pos_loud = s.stats().get("trackpos", 0)
        time.sleep(0.8)
        pos_loud2 = s.stats().get("trackpos", 0)
        record("AUDIO-05", muted < 5 and loud > 200 and pos_quiet2 == pos_quiet
               and pos_loud2 > pos_loud and s.stats()["fault"] == 0,
               "a muted window is silent and the track clock stops, unmuting resumes both",
               f"rms muted={muted:.1f} loud={loud:.1f}; "
               f"trackpos frozen {pos_quiet}->{pos_quiet2}, running {pos_loud}->{pos_loud2}")'''
assert a in t
p.write_text(t.replace(a, b, 1), encoding="utf-8")
print("AUDIO-05 checks the frozen track clock")
