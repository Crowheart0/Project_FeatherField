from pathlib import Path

p = Path("scripts/test.py")
t = p.read_text(encoding="utf-8")
a = t.index("def test_audio_edges(")
b = t.index("def test_track_edges(")
new = '''def _wav_rms_tail(path, seconds=1.0):
    """RMS of the last `seconds` of a 44.1 kHz stereo s16 WAV, read defensively."""
    import shutil
    import struct
    import tempfile
    tmp = Path(tempfile.gettempdir()) / "ff-window.wav"
    shutil.copyfile(path, tmp)
    data = tmp.read_bytes()
    if len(data) < 44:
        return 0.0
    use = int(44100 * 4 * seconds) // 4 * 4
    chunk = data[max(44, len(data) - use):]
    chunk = chunk[: len(chunk) // 4 * 4]
    if not chunk:
        return 0.0
    vals = struct.unpack("<%dh" % (len(chunk) // 2), chunk)
    return (sum(v * v for v in vals) / max(1, len(vals))) ** 0.5


def test_audio_edges(out, record):
    """AUDIO-05: muted windows are silent, unmuted windows carry the music, effects still fire."""
    with Session(out) as s:
        s.until(lambda: "SELFTEST failures=" in s.log())
        s.until(lambda: s.stats().get("phase") == 0 and s.stats().get("ins", 0) > 100000)
        s.tap_to_phase("ret", 7)
        s.tap_to_phase("z", 8)                      # the shanghai guide
        s.tap_to_phase("ret", 1)                    # into the field
        s.until(lambda: s.stats().get("playing") == 1)
        s.key("p", 120)
        s.until(lambda: s.stats()["playing"] == 0)
        time.sleep(1.2)
        muted = _wav_rms_tail(s.wav)
        s.key("p", 120)
        s.until(lambda: s.stats()["playing"] == 1)
        time.sleep(1.2)
        loud = _wav_rms_tail(s.wav)
        before = s.stats().get("effects", 0)
        s.press("esc")                              # pause plays the page effect
        s.until(lambda: s.state()["phase"] == 13)
        effects = s.stats().get("effects", 0)
        s.press("esc")
        s.until(lambda: s.state()["phase"] == 1)
        record("AUDIO-05", muted < 5 and loud > 200 and effects > before
               and s.stats()["fault"] == 0,
               "a muted window is silent, unmuting restores the music and UI effects still fire",
               f"rms muted={muted:.1f} loud={loud:.1f}; effects={before}->{effects}")


'''
p.write_text(t[:a] + new + t[b:], encoding="utf-8")
print("AUDIO-05 measures WAV RMS windows")
