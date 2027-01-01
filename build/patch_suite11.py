from pathlib import Path

p = Path("scripts/test.py")
t = p.read_text(encoding="utf-8")


def replace(name, nxt, body):
    global t
    a = t.index(f"def {name}(")
    b = t.index(f"def {nxt}(", a)
    t = t[:a] + body + t[b:]


audio = '''def test_audio_edges(out, record):
    """AUDIO-05: the music switch silences the DAC without losing the track."""
    with Session(out) as s:
        s.until(lambda: "SELFTEST failures=" in s.log())
        s.until(lambda: s.stats().get("phase") == 0 and s.stats().get("ins", 0) > 100000)
        s.tap_to_phase("ret", 7)
        s.tap_to_phase("z", 8)
        s.tap_to_phase("ret", 1)
        s.until(lambda: s.stats().get("playing") == 1)
        s.press("esc")
        s.until(lambda: s.state()["phase"] == 13)
        for _ in range(5):
            s.press("down")
        s.until(lambda: s.state()["menu_row"] == 5)
        t0, w0 = s.audio_time(), s.stats()["playing"]
        s.press("z")                               # MUSIC OFF
        s.until(lambda: s.stats().get("playing") == 0)
        quiet = s.audio_time()
        time.sleep(.9)
        q2 = s.audio_time()
        s.press("z")                               # MUSIC ON again
        s.until(lambda: s.stats().get("playing") == 1)
        s.press("z")                               # SOUND OFF then back on
        time.sleep(.5)
        playing, effects = s.stats()["playing"], s.stats().get("effects", 0)
        s.press("esc")
        s.until(lambda: s.state()["phase"] == 1)
        record("AUDIO-05", w0 == 1 and playing == 1 and (q2 - quiet) < 0.10
               and s.stats()["fault"] == 0,
               "music can be switched off mid-track (DAC freezes) and back on without a fault",
               f"playing {w0}->{playing}; muted seconds {quiet:.2f}->{q2:.2f}; effects={effects}")


'''

track = '''def test_track_edges(out, record):
    """TRACK-02: travelling re-selects the track that belongs to the region."""
    with Session(out) as s:
        s.until(lambda: "SELFTEST failures=" in s.log())
        s.until(lambda: s.stats().get("phase") == 0 and s.stats().get("ins", 0) > 100000)
        s.tap_to_phase("ret", 7)
        if s.state()["phase"] == 12:
            s.press("b")
            s.until(lambda: s.state()["phase"] == 7)
        seen = {}
        for map_id in (3, 6, 0):
            s.travel(map_id)
            time.sleep(.6)
            seen[map_id] = s.stats().get("track")
        record("TRACK-02", seen == {3: 2, 6: 3, 0: 1} and s.stats()["fault"] == 0,
               "each province selects its own music track (3->2, 6->3, 0->1)",
               f"tracks={seen}")


'''

save3 = '''def test_save_edges(out, record):
    """SAVE-03: loading an empty slot is refused instead of restoring junk."""
    with Session(out) as s:
        s.until(lambda: "SELFTEST failures=" in s.log())
        s.until(lambda: s.stats().get("phase") == 0 and s.stats().get("ins", 0) > 100000)
        s.tap_to_phase("ret", 7)
        s.tap_to_phase("z", 8)
        s.tap_to_phase("ret", 1)
        before = s.state()
        s.press("esc")
        s.until(lambda: s.state()["phase"] == 13)
        for _ in range(2):
            s.press("down")
        s.until(lambda: s.state()["menu_row"] == 2)
        s.press("z")
        s.until(lambda: s.state()["menu_screen"] == 2)
        s.press("z")                               # EMPTY slot
        time.sleep(.8)
        after = s.state()
        refused = after["menu_screen"] == 2 and after["score"] == before["score"] \\
            and after["seen"] == before["seen"] and after["energy"] == before["energy"]
        s.press("b")
        s.press("b")
        s.until(lambda: s.state()["phase"] == 1)
        record("SAVE-03", refused and s.stats()["fault"] == 0,
               "loading an empty slot keeps the session untouched and stays on the load page",
               f"screen={after['menu_screen']} score={before['score']}->{after['score']} "
               f"energy={before['energy']}->{after['energy']}")


'''

replace("test_audio_edges", "test_track_edges", audio)
replace("test_track_edges", "test_save_edges", track)
replace("test_save_edges", "test_guide_edges", save3)
p.write_text(t, encoding="utf-8")
print("AUDIO-05 / TRACK-02 / SAVE-03 rewritten")
