from pathlib import Path

p = Path("scripts/test.py")
t = p.read_text(encoding="utf-8")
a = t.index("def test_audio_edges(")
b = t.index("def test_track_edges(")
new = '''def test_audio_edges(out, record):
    """AUDIO-05: muting freezes the DAC, unmuting resumes it and effects still fire."""
    with Session(out) as s:
        s.until(lambda: "SELFTEST failures=" in s.log())
        s.until(lambda: s.stats().get("phase") == 0 and s.stats().get("ins", 0) > 100000)
        s.tap_to_phase("ret", 7)
        s.tap_to_phase("z", 8)                      # the shanghai guide
        s.tap_to_phase("ret", 1)                    # into the field
        s.until(lambda: s.stats().get("playing") == 1)
        s.key("p", 120)
        s.until(lambda: s.stats()["playing"] == 0)
        quiet = s.audio_time()
        time.sleep(1.0)
        quiet2 = s.audio_time()
        s.key("p", 120)
        s.until(lambda: s.stats()["playing"] == 1)
        loud = s.audio_time()
        time.sleep(1.0)
        loud2 = s.audio_time()
        before = s.stats().get("effects", 0)
        s.press("z")                                # an effect (talk / watch)
        s.until(lambda: s.stats().get("effects", 0) >= before, timeout=15)
        record("AUDIO-05", (quiet2 - quiet) < 0.05 and (loud2 - loud) > 0.2
               and s.stats()["playing"] == 1 and s.stats()["fault"] == 0,
               "P freezes the PCM stream while muted and resumes it on unmute, effects keep firing",
               f"muted {quiet:.2f}->{quiet2:.2f}; loud {loud:.2f}->{loud2:.2f}; "
               f"effects={before}->{s.stats().get('effects', 0)}")


'''
p.write_text(t[:a] + new + t[b:], encoding="utf-8")
print("AUDIO-05 uses the P shortcut in the field")
