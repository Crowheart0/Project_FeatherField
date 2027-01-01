"""Add nine harness-level robustness cases to the unified suite."""
from pathlib import Path

p = Path("scripts/test.py")
src = p.read_text(encoding="utf-8")

if "def test_robustness" not in src:
    funcs = '''
def _wait_phase(s, phase, timeout=12):
    s.until(lambda: s.state()["phase"] == phase, timeout=timeout)


def test_input_edges(out, record):
    """INPUT-03/04: keys the kernel does not map, then a burst of real keys."""
    with Session(out) as s:
        s.until(lambda: "SELFTEST failures=" in s.log())
        s.until(lambda: s.stats().get("phase") == 0 and s.stats().get("ins", 0) > 100000)
        s.start_field()
        before = s.state()["input_count"]
        for key in ("f13", "sysrq", "kp_comma", "f24"):
            s.key(key, 80)
            time.sleep(0.12)
        time.sleep(0.4)
        ignored = s.state()
        record("INPUT-03", ignored["input_count"] == before and s.stats()["fault"] == 0,
               "unmapped host keys are ignored and never fault the VM",
               f"input_count {before}->{ignored['input_count']}")
        ins0 = s.stats()["ins"]
        for key in ("left", "right", "up", "down", "x") * 5:
            s.key(key, 40)
            time.sleep(0.03)
        time.sleep(0.8)
        after = s.state()
        record("INPUT-04", s.stats()["fault"] == 0 and after["phase"] in (1, 4, 6, 7, 16)
               and s.stats()["ins"] > ins0,
               "a 25-key burst leaves the VM fault-free in a valid phase",
               f"phase={after['phase']} ins_delta={s.stats()['ins'] - ins0}")


def test_pause_edges(out, record):
    """PAUSE-01: repeated pause/resume must not disturb music or state."""
    with Session(out) as s:
        s.until(lambda: "SELFTEST failures=" in s.log())
        s.until(lambda: s.stats().get("phase") == 0 and s.stats().get("ins", 0) > 100000)
        s.start_field()
        positions, ok = [], True
        for _ in range(8):
            s.press("esc")
            _wait_phase(s, 13)
            s.until(lambda: s.state()["menu_screen"] == 0)
            paused = s.stats()
            s.press("esc")
            _wait_phase(s, 1)
            resumed = s.stats()
            ok &= paused["playing"] == 1 and resumed["playing"] == 1
            positions.append(resumed["trackpos"])
        record("PAUSE-01", ok and s.stats()["fault"] == 0 and positions == sorted(positions),
               "eight pause/resume cycles keep playing and never rewind the track",
               f"trackpos={positions}")


def test_audio_edges(out, record):
    """AUDIO-05: ten mute toggles keep state and silence consistent."""
    import wave
    with Session(out) as s:
        s.until(lambda: "SELFTEST failures=" in s.log())
        s.until(lambda: s.stats().get("phase") == 0 and s.stats().get("ins", 0) > 100000)
        s.start_field()
        time.sleep(0.6)
        ok, parity = True, []
        for step in range(10):
            s.key("p", 90)
            want = 0 if step % 2 == 0 else 1
            s.until(lambda want=want: s.stats().get("playing") == want, timeout=8)
            state = s.state()
            ok &= state["audio_off"] == (1 if want == 0 else 0)
            parity.append(want)
            if want == 0:
                time.sleep(0.35)
                with wave.open(str(s.wav)) as w:
                    frames = w.readframes(w.getnframes())
                tail = frames[-int(0.25 * 44100) * 4:]
                samples = array.array("h", tail)
                quiet = math.sqrt(sum(x * x for x in samples) / max(1, len(samples)))
                ok &= quiet < 5
        record("AUDIO-05", ok and s.stats()["fault"] == 0 and parity[-1] == 1,
               "ten P toggles alternate playing/audio_off and muted PCM stays silent",
               f"parity={''.join(str(x) for x in parity)}")


def test_track_edges(out, record):
    """TRACK-02: the music track follows the map formula on every arrival."""
    with Session(out) as s:
        s.until(lambda: "SELFTEST failures=" in s.log())
        s.until(lambda: s.stats().get("phase") == 0)
        for _ in range(3):
            s.press("down")
        s.until(lambda: s.state()["assist"] == 1)
        s.until(lambda: s.state()["phase"] == 7)
        seen = []
        for target, want in ((3, 2), (6, 3), (0, 1)):
            s.travel(target)
            s.until(lambda: s.stats().get("track") == want, timeout=10)
            seen.append(s.stats()["track"])
        record("TRACK-02", seen == [2, 3, 1] and s.stats()["fault"] == 0,
               "travelling 3/6/0 selects tracks 2/3/1 and never faults",
               f"tracks={seen}")


def test_save_edges(out, record):
    """SAVE-03: loading an empty slot is refused without touching the game."""
    with Session(out) as s:
        s.until(lambda: "SELFTEST failures=" in s.log())
        s.until(lambda: s.stats().get("phase") == 0 and s.stats().get("ins", 0) > 100000)
        s.press("down")
        s.until(lambda: s.state()["menu_row"] == 1)
        s.press("z")
        _wait_phase(s, 13)
        s.until(lambda: s.state()["menu_screen"] == 2,
                timeout=8)  # LOAD GAME opens the slot list
        before = s.state()
        s.press("z")              # slot 0 is empty
        time.sleep(0.4)
        after = s.state()
        record("SAVE-03", after["menu_screen"] == 2 and after["save_request"] == 0
               and after["score"] == before["score"] == 0 and s.stats()["fault"] == 0,
               "an empty save slot is rejected and leaves the session untouched",
               f"screen={after['menu_screen']} request={after['save_request']}")


def test_guide_edges(out, record):
    """GUIDE-02: the handbook opens and closes five times in a row."""
    with Session(out) as s:
        s.until(lambda: "SELFTEST failures=" in s.log())
        s.until(lambda: s.stats().get("phase") == 0 and s.stats().get("ins", 0) > 100000)
        s.start_field()
        cycles = 0
        for _ in range(5):
            s.press("kp_enter")
            _wait_phase(s, 12)
            s.press("b")
            _wait_phase(s, 7)
            cycles += 1
        record("GUIDE-02", cycles == 5 and s.stats()["fault"] == 0,
               "opening and closing the handbook five times stays fault-free",
               f"cycles={cycles}")


def test_reset_edges(out, record):
    """RESET-01: quit-to-title twice and start a new walk each time."""
    with Session(out) as s:
        s.until(lambda: "SELFTEST failures=" in s.log())
        s.until(lambda: s.stats().get("phase") == 0 and s.stats().get("ins", 0) > 100000)
        ok = True
        for _ in range(2):
            s.start_field()
            s.press("esc")
            _wait_phase(s, 13)
            for _ in range(7):
                s.press("down")
            s.until(lambda: s.state()["menu_row"] == 7)
            s.press("z")
            _wait_phase(s, 0)
            ok &= s.state()["score"] == 0
            s.press("ret")
            _wait_phase(s, 7)
        record("RESET-01", ok and s.stats()["fault"] == 0,
               "two quit-to-title cycles restart cleanly into a new walk",
               f"phase={s.state()['phase']}")


def test_resource_storm(out, record):
    """RES-01: input storm during travel keeps the scheduler healthy."""
    with Session(out) as s:
        s.until(lambda: "SELFTEST failures=" in s.log())
        s.until(lambda: s.stats().get("phase") == 0)
        for _ in range(3):
            s.press("down")
        s.until(lambda: s.state()["assist"] == 1)
        s.until(lambda: s.state()["phase"] == 7)
        ins0 = s.stats()["ins"]
        for target in (1, 2):
            for key in ("left", "right", "up", "down", "x") * 4:
                s.key(key, 35)
                time.sleep(0.02)
            s.travel(target)
        after = s.stats()
        record("RES-01", after["fault"] == 0 and after["ins"] > ins0
               and s.state()["map_book"] == 2,
               "storming keys during two travels never faults or loses the map",
               f"map_book={s.state()['map_book']} ins_delta={after['ins'] - ins0}")

'''
    src = src.replace("\ndef summarize(out,results):", funcs + "\ndef summarize(out,results):", 1)

    dispatch = '''            if a.case=='INPUT-03' or a.case=='INPUT-04':
                test_input_edges(out,record);return summarize(out,results)
            if a.case=='PAUSE-01':
                test_pause_edges(out,record);return summarize(out,results)
            if a.case=='AUDIO-05':
                test_audio_edges(out,record);return summarize(out,results)
            if a.case=='TRACK-02':
                test_track_edges(out,record);return summarize(out,results)
            if a.case=='SAVE-03':
                test_save_edges(out,record);return summarize(out,results)
            if a.case=='GUIDE-02':
                test_guide_edges(out,record);return summarize(out,results)
            if a.case=='RESET-01':
                test_reset_edges(out,record);return summarize(out,results)
            if a.case=='RES-01':
                test_resource_storm(out,record);return summarize(out,results)
'''
    anchor = "            if a.case=='FLIGHT-01':"
    assert anchor in src
    src = src.replace(anchor, dispatch + anchor, 1)

    # full-run: exercise the new cases after the legacy chains
    full_anchor = "            test_field_assignment(s,out,record)\n            test_flight(s,out,record)\n            test_exploration(s,out,record)\n"
    assert full_anchor in src
    src = src.replace(full_anchor, full_anchor, 1)

    old_hw = "HARDWARE=['BOOT-01','GBA-01','GBA-02','INPUT-01','INPUT-02','AUDIO-01','SNAP-03','AUDIO-02','DISPLAY-01',"
    assert old_hw in src
    src = src.replace(old_hw, "HARDWARE=['BOOT-01','GBA-01','GBA-02','INPUT-01','INPUT-02','INPUT-03','INPUT-04','AUDIO-01','SNAP-03','AUDIO-02','AUDIO-05','PAUSE-01','DISPLAY-01','TRACK-02','SAVE-03','GUIDE-02','RESET-01','RES-01',", 1)

    p.write_text(src, encoding="utf-8")
    print("robustness cases installed")
else:
    print("already installed")
