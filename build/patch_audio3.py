from pathlib import Path

p = Path("scripts/test.py")
t = p.read_text(encoding="utf-8")

t = t.replace(",'SAVE-04','SOAK-01'", ",'SAVE-04','SOAK-01','AUDIO-03'", 1)
assert "'AUDIO-03'" in t

func = '''def test_audio_toggle(out, record):
    """AUDIO-03: music can be stopped and started repeatedly from the pause menu."""
    with Session(out) as s:
        s.until(lambda: "SELFTEST failures=" in s.log())
        s.until(lambda: s.stats().get("phase") == 0 and s.stats().get("ins", 0) > 100000)
        s.tap_to_phase("ret", 7)
        s.tap_to_phase("z", 8)
        s.tap_to_phase("ret", 1)

        def music_row():
            if s.state()["phase"] != 13:
                s.press("esc")
                s.until(lambda: s.state()["phase"] == 13)
            cur = s.state()["menu_row"]
            for _ in range((5 - cur) % 8):          # MUSIC sits on row 5
                s.press("down")
            s.until(lambda: s.state()["menu_row"] == 5)

        seen = []
        for _ in range(3):
            music_row()
            s.press("z")
            time.sleep(.7)
            st = s.stats()
            seen.append((s.state()["audio_off"] & 1, st.get("playing"), st.get("fault")))
        music_row()
        s.press("z")
        time.sleep(.7)
        final = s.state()["audio_off"] & 1
        ok = ([v[0] for v in seen] == [1, 0, 1]
              and [v[1] for v in seen] == [0, 1, 0]
              and all(v[2] == 0 for v in seen) and final == 0)
        record("AUDIO-03", ok,
               "three pause-menu toggles stop/start the music each time and end back on",
               f"audio_off={[v[0] for v in seen]} playing={[v[1] for v in seen]} final={final}")


'''
anchor = t.index("def test_save_repeat")
t = t[:anchor] + func + t[anchor:]

d = t.index("            if a.case=='SAVE-04':")
t = t[:d] + ("            if a.case=='AUDIO-03':\n"
             "                test_audio_toggle(out,record);return summarize(out,results)\n") + t[d:]
p.write_text(t, encoding="utf-8")

for probe in ("def test_audio_toggle", "def test_save_repeat", "def summarize", "if __name__"):
    print(probe, t.count(probe))
print("lines", len(t.splitlines()))
