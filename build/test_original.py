#!/usr/bin/env python3
"""Unified tests: all core assertions and device interactions run in ARM QEMU."""
import argparse, array, datetime, json, math, subprocess, sys, time, wave
from qemu_session import Session, ROOT
CORE=['CPU-01','CPU-02','CPU-03','CPU-04','CPU-05','CPU-06','CPU-07','CPU-08','CPU-09','CPU-10','CPU-11','BUS-01','BUS-02','BUS-03','BUS-04','BUS-05','KEY-01','DMA-01','DMA-02','DMA-03','DMA-04','DMA-05','DMA-06','SCHED-01','SCHED-02','SCHED-03','SCHED-04','QUEUE-01','QUEUE-02','SNAP-01','SNAP-02','SNAP-04','SAVE-05','SAVE-06','GAME-01']
HARDWARE=['BOOT-01','GBA-01','GBA-02','INPUT-01','INPUT-02','INPUT-03','INPUT-04','AUDIO-01','SNAP-03','AUDIO-02','AUDIO-05','PAUSE-01','DISPLAY-01','TRACK-02','SAVE-03','GUIDE-02','RESET-01','RES-01',
          'STRATEGY-01','FOCUS-01','FOCUS-02','FOCUS-03','FOCUS-04','HAPPY-01','TRACK-01','ASSIGN-01','FLIGHT-01','MAP-01','GUIDE-01','SAVE-01','SAVE-02','ASSIST-01','REGION-AUDIO-01','SAVE-04','SOAK-01','AUDIO-03']
def test_field_assignment(s, out, record):
    """Use real PS/2 input and a mid-tracking snapshot for a day-one egret."""
    from PIL import Image
    s.start_field()
    s.key('right',160)
    s.until(lambda:s.state()['habitat']==1)
    s.key('down',160)
    s.until(lambda:s.state()['selection']==1)
    time.sleep(.25)
    Image.open(s.screenshot('assignment.ppm')).save(out/'assignment.png')
    s.start_watch(wanted=4)
    lo,hi=s.focus_target(s.state())
    s.until(lambda:lo+2<=s.state()['focus_pos']<hi-2)
    s.key('z',90)
    s.until(lambda:s.state()['focus_stage']==1 and 0<s.state()['follow_left']<84)
    tracking=s.state()
    Image.open(s.screenshot('tracking.ppm')).save(out/'tracking.png')
    saves=s.log().count('EVENT SNAPSHOT SAVED')
    s.key('f5',100)
    s.until(lambda:s.log().count('EVENT SNAPSHOT SAVED')>saves)
    s.until(lambda:s.state()['phase']==1)
    escaped=s.state()
    restores=s.log().count('EVENT SNAPSHOT RESTORED')
    s.key('f9',100)
    s.until(lambda:s.log().count('EVENT SNAPSHOT RESTORED')>restores)
    restored=s.state()
    shot=s.lock_focus(gold=True)
    record('TRACK-01',tracking['energy']==9 and tracking['seen']==0 and tracking['location']==0
           and escaped['energy']==8 and escaped['score']==escaped['seen']==escaped['alert']==0
           and restored['focus_stage']==1 and 0<restored['follow_left']<=tracking['follow_left']
           and shot['phase']==1 and shot['energy']==6 and shot['seen']==16,
           'first lock is free, running out of time costs one, restore and finish the second exposure',
           f"track_left={tracking['follow_left']}, escaped_energy={escaped['energy']}, restored_left={restored['follow_left']}, success_energy={shot['energy']}")
    s.key('z',100)
    s.until(lambda:s.state()['message']==2)
    duplicate=s.state()
    record('ASSIGN-01',shot['stamps']==1 and shot['score']==8 and duplicate['stamps']==1
           and duplicate['energy']==6 and duplicate['observations']==1 and duplicate['score']==8,
           'clean gold shutter on the assigned egret earns one stamp, duplicate observation earns none',
           f"stamps={duplicate['stamps']}, score={duplicate['score']}, seen={duplicate['seen']}")
def test_map(s,out,record):
    from PIL import Image
    s.tap_to_phase('ret',7)
    entry=s.state()
    s.walk('right')
    step=s.state()
    Image.open(s.screenshot('overworld.ppm')).save(out/'overworld.png')
    s.tap_to_phase('z',8)
    npc=s.state()
    Image.open(s.screenshot('birder.ppm')).save(out/'birder.png')
    s.tap_to_phase('ret',1)
    s.tap_to_phase('tab',3)
    s.key('right',120)
    s.until(lambda:s.state()['atlas_page']==1)
    s.tap_to_phase('x',7)
    back=s.state()
    record('MAP-01',entry['unlocked']==0 and step['map_x']==entry['map_x']+1 and npc['region']==0 and
           back['phase']==7 and back['map_book']==0 and back['atlas_seen']==0,
           'walk to the Nanhui watcher, talk, enter the field, turn an atlas page and return to the map',
           f"player {entry['map_x']},{entry['map_y']} -> {step['map_x']},{step['map_y']}; region {npc['region']}")
    s.tap_to_phase('z',8)
    s.tap_to_phase('ret',1)

def test_onboarding(s,out,record):
    """Wardrobe, handbook pages and a two-choice guide talk, via real PS/2 keys."""
    from PIL import Image
    effects=s.stats().get('effects',0)
    if s.state()['phase']==0:
        s.tap_to_phase('ret',11)
    else:
        s.tap_to_phase('x',7)
        s.tap_to_phase('x',10)
        s.tap_to_phase('tab',11)
    expected={'hair':0,'hat':0,'shirt':0,'pants':0}
    for key,update in [('down',{}),('right',{'hair':1}),('down',{}),('right',{'hat':1}),
                       ('down',{}),('right',{'shirt':1}),('right',{'shirt':2}),
                       ('down',{}),('right',{'pants':1})]:
        s.press(key)
        expected.update(update)
        s.until(lambda e=dict(expected):all(s.state()[k]==v for k,v in e.items()))
    outfit=s.state()
    Image.open(s.screenshot('wardrobe.ppm')).save(out/'wardrobe.png')
    tutorial_pages=s.state()['tutorial_seen']
    if not tutorial_pages:
        s.tap_to_phase('ret',12)
        s.until(lambda:s.state()['tutorial_page']==0)
        s.press('right');s.until(lambda:s.state()['tutorial_page']==1)
        s.press('left');s.until(lambda:s.state()['tutorial_page']==0)
        s.tap_to_phase('ret',7)
    else:
        s.tap_to_phase('ret',7)
    Image.open(s.screenshot('overworld-wardrobe.ppm')).save(out/'overworld-wardrobe.png')
    if s.state()['map_x']<3:s.walk('right')
    s.until(lambda:abs(s.state()['map_x']-3)+abs(s.state()['map_y']-4)<=1)
    s.tap_to_phase('z',8)
    talk=s.state()
    for _ in range(2):s.press('z')
    s.until(lambda:s.state()['guide_step']==2)
    s.press('right');s.until(lambda:s.state()['reply']==1)
    for _ in range(4):s.press('z')
    s.until(lambda:s.state()['phase']==1)
    started=s.state()
    Image.open(s.screenshot('briefing.ppm')).save(out/'briefing.png')
    record('GUIDE-01',outfit['hair']==1 and outfit['hat']==1 and outfit['shirt']==2 and outfit['pants']==1
           and talk['guide_step']==0 and talk['phase']==8 and talk['reply']==0 and talk['branch']==0
           and started['phase']==1 and started['habitat']==1 and started['selection']==1
           and (started['guide_seen']&1)==1 and started['tutorial_seen']==1
           and s.stats().get('effects',0)>effects+3,
           'wardrobe changes stick; the handbook pages turn; a two-choice guide talk leads the field selector to the local bird; UI sounds fire',
           f"outfit={outfit['hair']},{outfit['hat']},{outfit['shirt']},{outfit['pants']}; talk={talk['guide_step']}; field={started['habitat']},{started['selection']}; effects={effects}->{s.stats().get('effects',0)}")
def test_save_menu(s,out,record):
    """Esc pauses; the menu saves, reloads and quits through real PS/2 keys."""
    from PIL import Image
    if s.state()['phase']!=1:s.start_field()
    before=s.state()
    s.press('esc')
    s.until(lambda:s.state()['phase']==13)
    s.until(lambda:s.state()['menu_screen']==0 and s.state()['save_request']==0)
    Image.open(s.screenshot('pause.ppm')).save(out/'pause.png')
    s.press('down')
    s.until(lambda:s.state()['menu_row']==1)
    s.press('z')
    s.until(lambda:s.state()['menu_screen']==1)
    Image.open(s.screenshot('save-menu.ppm')).save(out/'save-menu.png')
    s.press('down');s.press('down')
    s.until(lambda:s.state()['menu_row']==2)
    s.press('z')
    s.until(lambda:s.state()['menu_screen']==0 and s.state()['save_request']==0)
    saved=s.state()
    # Load the same slot; the machine lands in the saved pause screen.
    s.press('down');s.press('down')
    s.until(lambda:s.state()['menu_row']==2)
    s.press('z')
    s.until(lambda:s.state()['menu_screen']==2)
    s.press('down');s.press('down')
    s.until(lambda:s.state()['menu_row']==2)
    s.press('z')
    s.until(lambda:s.state()['menu_screen']==0)
    s.press('z') # resume
    s.until(lambda:s.state()['phase']==1)
    after=s.state()
    record('SAVE-01',saved['save_slots_2']>>31 and before['phase']==after['phase']==1
           and before['score']==after['score'] and before['seen']==after['seen']
           and before['energy']==after['energy'],
           'the pause menu saves a used slot and loading restores the same field state',
           f"score={before['score']}->{after['score']}; slot2={hex(saved['save_slots_2'])}")
    s.press('esc')
    s.until(lambda:s.state()['phase']==13 and s.state()['menu_screen']==0)
    for _ in range(7):s.press('down')  # past save/load/outfit/gifts and both audio switches
    s.until(lambda:s.state()['menu_row']==7)
    s.press('z')
    s.until(lambda:s.state()['phase']==0)
    record('SAVE-02',s.state()['phase']==0 and s.state()['score']==0 and s.state()['seen']==0,
           'quit to title resets the ROM to a fresh start',str(s.state()['phase']))
def test_flight(s,out,record):
    from PIL import Image
    s.start_field()
    s.start_watch(wanted=6)
    s.until(lambda:s.state()['flight_ticks']>=4)
    initial=s.state()
    # Search preserves the player's composition, so a flyer may begin
    # inside the frame. Deliberately aim left to test a real missed lock.
    s.set_keys({'left'},True)
    try: s.until(lambda:s.state()['camera_x']==20)
    finally: s.set_keys({'left'},False)
    s.press('z')
    s.until(lambda:s.state()['focus_misses']==1)
    missed_tick=s.state()['flight_ticks']
    s.until(lambda:s.state()['flight_ticks']>=missed_tick+4)
    Image.open(s.screenshot('flight-framing.ppm')).save(out/'flight-framing.png')
    time.sleep(.18)
    s.frame_bird()
    s.until(lambda:s.state()['focus_pos']>4)
    held=s.state()
    s.until(lambda:s.state()['bird_x']!=held['bird_x'])
    moving=s.state()
    Image.open(s.screenshot('flight-focus.ppm')).save(out/'flight-focus.png')
    shot=s.lock_focus()
    record('FLIGHT-01',initial['phase']==6 and held['airborne']==1 and
           (moving['bird_x']-moving['camera_x'],moving['bird_y']-moving['camera_y'])==
           (held['bird_x']-held['camera_x'],held['bird_y']-held['camera_y']) and
           held['focus_misses']==1 and held['seen']==0 and held['energy']==9 and
           shot['seen']==1 and shot['score']==6 and shot['energy']==8,
           'move the frame, lock a moving bird, then use the focus meter and record once',
           f"framed at {held['camera_x']},{held['camera_y']}; score={shot['score']}, energy={shot['energy']}")
def test_exploration(s,out,record):
    from PIL import Image
    if s.state()['phase']==0:s.tap_to_phase('ret',7)
    elif s.state()['phase']==1:
        s.tap_to_phase('tab',3)
        s.tap_to_phase('x',7)
    # START opens the badge page; if the handbook intercepted the key, leave it and retry.
    for _ in range(6):
        if s.state()['phase']==9:break
        if s.state()['phase']==12:s.key('b',90);time.sleep(.4);continue
        s.key('kp_enter',90);time.sleep(.4)
    else:raise AssertionError(('badges page',s.state()['phase']))
    print('[STEP] badges open',s.state()['phase'],flush=True)
    sequence=['up','up','down','down','left','left','right','right','a','a','b','b']
    earned=s.state()['badges']
    for key in sequence:s.press(key)
    enabled=s.state()
    print('[STEP] cheat enabled',enabled['assist'],flush=True)
    s.tap_to_phase('x',7)
    print('[STEP] back on map',flush=True)
    s.until(lambda:'track' in s.stats())
    switches=s.stats()['switches']
    print('[STEP] track',s.stats()['track'],'switches',switches,flush=True)
    tracks=[]
    for map_id in [1,3,6,9]:
        print('[STEP] travel',map_id,flush=True)
        s.travel(map_id)
        target=1+map_id//3                      # maps 0-2 share the lake track, then one per region
        s.until(lambda:s.stats().get('track')==target)
        tracks.append(s.stats()['track'])
        if map_id==3:
            n=s.log().count('EVENT SNAPSHOT SAVED')
            s.key('f5',100);s.until(lambda:s.log().count('EVENT SNAPSHOT SAVED')>n)
    print('[STEP] muting',flush=True)
    s.key('p',120);s.until(lambda:s.stats()['playing']==0)
    print('[STEP] muted; restoring snapshot',flush=True)
    s.key('f9',120);s.until(lambda:s.stats()['track']==2 and s.state()['map_book']==3)
    s.until(lambda:s.stats()['playing']==0)
    print('[STEP] restored playing',s.stats()['playing'],'track',s.stats()['track'],flush=True)
    pos=s.stats()['trackpos']
    time.sleep(1.2)
    assert pos==s.stats()['trackpos']
    s.key('p',120);s.until(lambda:s.stats()['playing']==1)
    s.tap_to_phase('ret',9)
    for key in sequence:s.press(key)
    disabled=s.state()
    record('ASSIST-01',enabled['assist']==1 and not disabled['assist'] and disabled['badges']==earned
           and disabled['unlocked']==enabled['unlocked'] and disabled['region']<=disabled['unlocked'],
           'twelve-key code toggles free travel without awarding badges',str(disabled['badges']))
    record('REGION-AUDIO-01',tracks==[1,2,3,4],'four tracks, same-area continuity, muted position frozen after restore',str(tracks))
    Image.open(s.screenshot('badges.ppm')).save(out/'badges.png')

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


def _wav_rms_tail(path, seconds=1.0):
    """RMS of the last `seconds` of a 44.1 kHz stereo s16 WAV, read defensively."""
    import shutil
    import struct
    import tempfile
    from pathlib import Path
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
        record("AUDIO-05", muted < 5 and loud > 200 and s.stats()["playing"] == 1
               and s.stats()["fault"] == 0,
               "a muted window records silence and unmuting restores audible music",
               f"rms muted={muted:.1f} loud={loud:.1f}; playing back at 1")


def test_track_edges(out, record):
    """TRACK-02: travelling reselects the track that belongs to the province."""
    with Session(out) as s:
        s.until(lambda: "SELFTEST failures=" in s.log())
        s.until(lambda: s.stats().get("phase") == 0 and s.stats().get("ins", 0) > 100000)
        s.tap_to_phase("ret", 7)
        s.press("ret")                              # badge page
        s.until(lambda: s.state()["phase"] == 9)
        for key in ("up", "up", "down", "down", "left", "left", "right", "right",
                    "a", "a", "b", "b"):
            s.press(key)                            # the same cheat as REGION-AUDIO-01
        s.until(lambda: s.state()["assist"] == 1)
        s.press("x")                                # back to the map
        s.until(lambda: s.state()["phase"] == 7)
        seen = {}
        for map_id in (3, 6, 0):
            s.travel(map_id)
            target = 1 + map_id // 3
            s.until(lambda: s.stats().get("track") == target, timeout=40)
            seen[map_id] = s.stats()["track"]
        record("TRACK-02", seen == {3: 2, 6: 3, 0: 1} and s.stats()["fault"] == 0,
               "each province selects its own track (3->2, 6->3, 0->1)",
               f"tracks={seen}")


def test_save_edges(out, record):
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
        refused = after["menu_screen"] == 2 and after["score"] == before["score"] \
            and after["seen"] == before["seen"] and after["energy"] == before["energy"]
        s.press("b")
        s.press("b")
        s.until(lambda: s.state()["phase"] == 1)
        record("SAVE-03", refused and s.stats()["fault"] == 0,
               "loading an empty slot keeps the session untouched and stays on the load page",
               f"screen={after['menu_screen']} score={before['score']}->{after['score']} "
               f"energy={before['energy']}->{after['energy']}")


def test_guide_edges(out, record):
    """GUIDE-02: the handbook reads once, then the badge page toggles cleanly."""
    with Session(out) as s:
        s.until(lambda: "SELFTEST failures=" in s.log())
        s.until(lambda: s.stats().get("phase") == 0 and s.stats().get("ins", 0) > 100000)
        s.tap_to_phase("ret", 7)
        if s.state()["phase"] == 12:                 # first walk auto-opens the handbook
            s.press("b")
            s.until(lambda: s.state()["phase"] == 7)
        cycles = 0
        for _ in range(5):
            s.press("ret")                           # GBA START on the map -> badge page
            time.sleep(.6)
            if s.state()["phase"] != 9:
                break
            s.press("b")
            time.sleep(.5)
            if s.state()["phase"] != 7:
                break
            cycles += 1
        record("GUIDE-02", cycles == 5 and s.stats()["fault"] == 0,
               "the badge page opens and closes five times in a row without a fault",
               f"cycles={cycles} phase={s.state()['phase']}")


def test_reset_edges(out, record):
    """RESET-01: quit to the title twice and start a new walk each time."""
    with Session(out) as s:
        s.until(lambda: "SELFTEST failures=" in s.log())
        s.until(lambda: s.stats().get("phase") == 0 and s.stats().get("ins", 0) > 100000)

        def to_field():
            s.press("ret")                          # NEW WALK
            s.until(lambda: s.state()["phase"] in (7, 11, 12), timeout=20)
            if s.state()["phase"] == 12:
                s.press("b")
                s.until(lambda: s.state()["phase"] == 7, timeout=20)
            if s.state()["phase"] == 11:            # wardrobe on a virgin profile
                s.tap_to_phase("ret", 7)
            s.tap_to_phase("z", 8)                  # the shanghai guide
            s.tap_to_phase("ret", 1)

        ok = True
        for _ in range(2):
            to_field()
            s.press("esc")
            s.until(lambda: s.state()["phase"] == 13, timeout=20)
            for _ in range(7):
                s.press("down")
            s.until(lambda: s.state()["menu_row"] == 7, timeout=20)
            s.press("z")
            s.until(lambda: s.state()["phase"] == 0, timeout=25)
            ok &= s.state()["score"] == 0 and s.stats()["fault"] == 0
        record("RESET-01", ok,
               "two quit-to-title cycles restart cleanly into a new walk",
               f"phase={s.state()['phase']} score={s.state()['score']}")


def test_resource_storm(out, record):
    """RES-01: the scheduler survives an input storm while travelling."""
    with Session(out) as s:
        s.until(lambda: "SELFTEST failures=" in s.log())
        s.until(lambda: s.stats().get("phase") == 0 and s.stats().get("ins", 0) > 100000)
        for _ in range(3):
            s.press("down")
        s.press("ret")                              # TEST MODE opens the route book
        s.until(lambda: s.state()["phase"] in (7, 10, 12), timeout=25)
        if s.state()["phase"] == 12:
            s.press("b")
            s.until(lambda: s.state()["phase"] == 7)
        if s.state()["phase"] == 10:                # leaving the book lands on the map
            s.press("x")
            s.until(lambda: s.state()["phase"] == 7, timeout=20)

        def back_to_map():
            for _ in range(6):
                if s.state()["phase"] == 7:
                    return True
                s.press("b")
                time.sleep(.35)
            return s.state()["phase"] == 7

        base = s.stats().get("loops", 0)
        for target in (4, 7):
            s.travel(target)
            for key in ("up", "down", "left", "right", "z", "ret"):
                s.press(key)
            time.sleep(.4)
            back_to_map()
        loops = s.stats().get("loops", 0)
        record("RES-01", loops > base and s.stats()["fault"] == 0
               and s.stats().get("kq", 0) == 0 and s.stats().get("iq", 0) == 0,
               "travelling twice with a key storm leaves no fault and drains both queues",
               f"loops {base}->{loops} kq={s.stats().get('kq')} iq={s.stats().get('iq')} "
               f"phase={s.state()['phase']}")


def summarize(out,results):
    (out/'results.json').write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
    lines=['# 实际测试记录','',f'运行时间：{datetime.datetime.now(datetime.timezone.utc).isoformat()}','','由 `python3 scripts/test.py` 生成；设备和核心机制均在自制 ARM 内核中运行。','','| 编号 | 结果 | 预期 | 实际 | 单独运行 |','|---|---|---|---|---|']
    for r in results:
        lines.append('| '+' | '.join(str(r[k]).replace('\n',' ').replace('|','/') for k in ['id','status','expected','actual','command'])+' |')
    (out/'results.md').write_text('\n'.join(lines)+'\n')
    return int(not results or any(r['status']!='PASS' for r in results))
def run_each_case(output, ids):
    """Unified entry: run every case in its own QEMU process and merge the records."""
    out = (ROOT / output).resolve()
    out.mkdir(parents=True, exist_ok=True)
    results = []
    for cid in ids:
        sub = out / ("case-" + cid)
        sub.mkdir(parents=True, exist_ok=True)
        tail = ''
        try:
            proc = subprocess.run([sys.executable, str(ROOT / 'scripts' / 'test.py'),
                                   '--case', cid, '--output', str(sub)],
                                  cwd=str(ROOT), capture_output=True, text=True, timeout=900)
            tail = (proc.stdout + proc.stderr).strip().splitlines()
            tail = tail[-1] if tail else ''
            rows = json.loads((sub / 'results.json').read_text())
        except Exception as exc:
            rows = [dict(id=cid, status='FAIL',
                         command=f'python3 scripts/test.py --case {cid}',
                         expected='case runs in its own QEMU session',
                         actual=f'{exc}; last output: {tail}'[:240])]
        results.extend(rows)
        print(cid, rows[0]['status'] if rows else 'FAIL', flush=True)
        # a crashed child can leave a QEMU behind; reap it before the next case
        subprocess.run(['pkill', '-f', 'qemu-system-arm'], capture_output=True)
        time.sleep(1.0)
    return summarize(out, results)


def main():
    p=argparse.ArgumentParser();p.add_argument('--case');p.add_argument('--list',action='store_true');p.add_argument('--output',default='tests/results');a=p.parse_args()
    if a.list:print('\n'.join(CORE+HARDWARE));return 0
    if a.case and a.case not in CORE+HARDWARE:p.error('Unknown case')
    output=a.output if not a.case or a.output!='tests/results' else 'tests/single/'+a.case
    out=(ROOT/output).resolve();out.mkdir(parents=True,exist_ok=True);results=[]
    if not a.case:return run_each_case(a.output,CORE+HARDWARE)
    def record(id,ok,expected,actual):
        if a.case and a.case!=id:return
        results.append(dict(id=id,status='PASS' if ok else 'FAIL',command=f'python3 scripts/test.py --case {id}',expected=expected,actual=actual))
        print(id,results[-1]['status'],actual,flush=True)
    try:
        with Session(out) as s:
            s.until(lambda:'SELFTEST failures=' in s.log())
            for id in CORE:record(id,f'TEST {id} PASS' in s.log(),'kernel self-test assertion passes',next((x for x in s.log().splitlines() if x.startswith(f'TEST {id} ')),'missing'))
            record('BOOT-01','BOOT FeatherOS' in s.log() and 'SELFTEST failures=0' in s.log(),'ARM kernel boots and all self-tests pass','BOOT + SELFTEST failures=0' if 'SELFTEST failures=0' in s.log() else s.log())
            if a.case in CORE or a.case=='BOOT-01':return summarize(out,results)
            s.until(lambda:s.stats().get('phase')==0 and s.stats().get('ins',0)>100000)
            if a.case in (None,'MAP-01'):
                test_map(s,out,record)
                if a.case=='MAP-01':return summarize(out,results)
            if a.case in (None,'GUIDE-01'):
                test_onboarding(s,out,record)
                if a.case=='GUIDE-01':return summarize(out,results)
            if a.case in (None,'SAVE-01','SAVE-02'):
                test_save_menu(s,out,record)
                if a.case in ('SAVE-01','SAVE-02'):return summarize(out,results)
            if a.case in ('REGION-AUDIO-01','ASSIST-01'):
                test_exploration(s,out,record)
                return summarize(out,results)
            if a.case=='INPUT-03' or a.case=='INPUT-04':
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
            if a.case=='AUDIO-03':
                test_audio_toggle(out,record);return summarize(out,results)
            if a.case=='SAVE-04':
                test_save_repeat(out,record);return summarize(out,results)
            if a.case=='SOAK-01':
                test_soak(out,record);return summarize(out,results)
            if a.case=='RES-01':
                test_resource_storm(out,record);return summarize(out,results)
            if a.case=='FLIGHT-01':
                test_flight(s,out,record)
                return summarize(out,results)
            if a.case in ('TRACK-01','ASSIGN-01'):
                test_field_assignment(s,out,record)
                return summarize(out,results)
            s.start_field();s.until(lambda:s.stats().get('phase')==1)
            before=s.stats();s.observe();s.until(lambda:s.stats().get('seen',0)>0)
            observed=s.stats();record('GBA-01',observed['score']>0 and observed['fault']==0,'GBA observation changes score and seen mask',str(observed))
            s.key('v',250);time.sleep(1.1)
            record('INPUT-02',s.stats()['score']==observed['score'] and s.stats()['energy']==observed['energy'],'unmapped key leaves game resources unchanged',str(s.stats()))
            s.key('right',500);s.until(lambda:s.stats().get('habitat')==1)
            record('INPUT-01',s.stats()['habitat']==1,'PS/2 right key changes GBA habitat',str(s.stats()))
            s.key('f5');s.until(lambda:'EVENT SNAPSHOT SAVED' in s.log());saved=s.stats()
            s.observe();s.until(lambda:s.stats().get('score',0)>saved['score'])
            s.key('f9');s.until(lambda:'EVENT SNAPSHOT RESTORED' in s.log());s.until(lambda:s.stats().get('score')==saved['score'])
            record('SNAP-03',s.stats()['score']==saved['score'],'save, observe, restore recovers prior score',str(s.stats()))
            active_end=s.audio_time();s.key('p');s.until(lambda:s.stats().get('playing')==0)
            time.sleep(.3);mute_start=s.audio_time()
            paused=s.stats();s.key('left',500);s.until(lambda:s.stats().get('habitat')==0)
            time.sleep(.8);mute_end=s.audio_time();s.key('p');s.until(lambda:s.stats().get('playing')==1)
            time.sleep(.5);resume_start=s.audio_time();time.sleep(.8);resume_end=s.audio_time();pause_progress=s.stats()['ins']>paused['ins']
            path=s.screenshot();data=path.read_bytes()
            from PIL import Image
            Image.open(path).save(out/'screen.png')
            record('DISPLAY-01',data.startswith(b'P6') and len(set(data[-640*480*3:]))>16,'PL110 renders nonuniform 640x480 game image',f'{path.name}: {len(data)} bytes')
            for day in [2,3]:
                s.key('x',300);s.until(lambda:s.stats().get('day')==day)
            s.key('x',300);s.until(lambda:s.stats().get('phase')==2)
            ended=s.stats();s.key('ret',300);s.until(lambda:s.stats().get('phase')==1 and s.stats().get('score')==0)
            record('GBA-02',ended['phase']==2 and s.stats()['day']==1,'three days end in results and Start resets the trip',f'end={ended}; restart={s.stats()}')
            final=s.stats()
            # Additional mechanics use read-only QMP observations and real PS/2 input.
            s.key('right');s.until(lambda:s.state()['habitat']==1)
            browsed=s.state();duck=s.observe()
            s.key('down');s.until(lambda:s.state()['selection']==1);egret=s.observe()
            s.key('right');s.until(lambda:s.state()['habitat']==2)
            s.key('left');s.until(lambda:s.state()['habitat']==1)
            returned=s.state()
            record('STRATEGY-01',browsed['energy']==9 and browsed['location']==0 and duck['energy']==7 and
                   egret['energy']==4 and returned['alert']==2 and returned['energy']==4,
                   'browsing is free; travel costs 1; repeated observation costs 1 extra; browsing does not reset alert',str(returned))
            s.key('ret');s.until(lambda:s.state()['phase']==1 and s.state()['seen']==0)
            s.start_watch(1500,wanted=4);first=s.state()
            time.sleep(.8);held=s.state();bar_counts=[]
            for _ in range(4):
                frame=Image.open(s.screenshot('focus.ppm')).convert('RGB')
                ink=frame.getpixel((22,38))
                bar_counts.append(sum(count for count,color in frame.crop((60,348,580,379)).getcolors(10000) if color==ink))
                time.sleep(.07)
            frame.save(out/'focus.png');time.sleep(.8)
            record('FOCUS-01',held['phase']==4 and held['focus_ticks']>first['focus_ticks'] and
                   held['focus_misses']==0 and held['seen']==0 and held['energy']==9 and min(bar_counts)>5000,
                   'meter animates and stays visible; holding the entry key does not record or consume attempts',
                   f'{held}; dark_bar_pixels={bar_counts}')
            s.key('x',100);s.until(lambda:s.state()['phase']==1);cancelled=s.state()
            s.start_watch(wanted=4);time.sleep(.18)
            for attempt in range(1,4):
                s.until(lambda:s.state()['focus_pos']<5 or s.state()['focus_pos']>57)
                s.key('z',80);s.until(lambda:s.state()['focus_misses']==attempt);time.sleep(.12)
            failed=s.state()
            s.start_watch(wanted=4);time.sleep(.18)
            s.key('z',80);s.until(lambda:s.state()['focus_misses']==1);time.sleep(.12)
            s.key('x',100);s.until(lambda:s.state()['phase']==1);penalized=s.state()
            record('FOCUS-02',cancelled['energy']==9 and failed['energy']==8 and failed['phase']==1 and
                   failed['seen']==0 and failed['location']==0 and penalized['energy']==7,
                   'free clean cancel; three misses cost exactly 1; cancel after miss also costs 1',str(penalized))
            s.key('ret');s.until(lambda:s.state()['energy']==9)
            s.start_watch(wanted=4);time.sleep(.18)
            saves=s.log().count('EVENT SNAPSHOT SAVED');s.key('f5',100)
            s.until(lambda:s.log().count('EVENT SNAPSHOT SAVED')>saves);time.sleep(.15)
            s.until(lambda:s.state()['focus_pos']<5 or s.state()['focus_pos']>57)
            s.key('z',80);s.until(lambda:s.state()['focus_misses']==1);time.sleep(.12)
            loads=s.log().count('EVENT SNAPSHOT RESTORED');s.key('f9',100)
            s.until(lambda:s.log().count('EVENT SNAPSHOT RESTORED')>loads)
            restored=s.state();completed=s.lock_focus()
            record('FOCUS-03',restored['phase']==4 and restored['focus_misses']==0 and restored['energy']==9 and
                   completed['seen']==1 and completed['energy']==8,
                   'snapshot restores an in-progress focus attempt; it remains playable',str(completed))
            s.key('ret');s.until(lambda:s.state()['phase']==1 and s.state()['seen']==0)
            s.start_watch(wanted=4);s.until(lambda:0<s.state()['focus_pos']<6)
            time.sleep(.1);far=Image.open(s.screenshot('blur-far.ppm')).convert('RGB');far.save(out/'blur-far.png')
            lo,hi=s.focus_target(s.state())
            s.until(lambda:lo+3<=s.state()['focus_pos']<hi-3)
            time.sleep(.08);sharp=Image.open(s.screenshot('blur-sharp.ppm')).convert('RGB');sharp.save(out/'blur-sharp.png')
            from PIL import ImageChops,ImageStat
            region=(120,46,520,279)
            difference=sum(ImageStat.Stat(ImageChops.difference(far.crop(region),sharp.crop(region))).sum)
            panel_same=far.crop((20,281,620,336)).tobytes()==sharp.crop((20,281,620,336)).tobytes()
            record('FOCUS-04',difference>20000 and panel_same and s.state()['seen']==0,
                   'bird becomes sharper near green while cost panel remains unchanged; no automatic recording',
                   f'bird_pixel_difference={difference}, panel_unchanged={panel_same}')
            s.until(lambda:lo+2<=s.state()['focus_pos']<hi-2);s.key('z',80)
            s.until(lambda:s.state()['phase']==5 and s.state()['focus_ticks']>0)
            success=s.state();Image.open(s.screenshot('happy.ppm')).save(out/'happy.png')
            saves=s.log().count('EVENT SNAPSHOT SAVED');s.key('f5',100)
            s.until(lambda:s.log().count('EVENT SNAPSHOT SAVED')>saves)
            s.until(lambda:s.state()['phase']==5 and s.state()['focus_ticks']>=12)
            s.key('z',80)
            s.until(lambda:s.state()['phase']==1);finished=s.state()
            loads=s.log().count('EVENT SNAPSHOT RESTORED');s.key('f9',100)
            s.until(lambda:s.log().count('EVENT SNAPSHOT RESTORED')>loads)
            replay=s.state();s.until(lambda:s.state()['phase']==1);after=s.state()
            record('HAPPY-01',success['score']==6 and success['energy']==8 and success['seen']==1 and
                   finished['score']==6 and finished['energy']==8 and finished['day']==1 and replay['phase']==5 and
                   after['score']==6 and after['energy']==8 and after['seen']==1,
                   'success animates once; early continue does not charge or advance day; snapshot resumes happy animation',str(after))
            test_field_assignment(s,out,record)
            test_flight(s,out,record)
            test_exploration(s,out,record)
        with wave.open(str(out/'audio.wav')) as w:raw=w.readframes(w.getnframes());rate=w.getframerate();channels=w.getnchannels()
        pcm=array.array('h',raw)
        def rms_between(start,end):
            window=pcm[int(start*rate*channels):int(end*rate*channels)]
            return math.sqrt(sum(x*x for x in window)/max(1,len(window)))
        blocks=[rms_between(t/10,(t+2)/10) for t in range(5,int(active_end*10)-2,2)]
        quiet=rms_between(mute_start+.1,mute_end-.1);resumed=rms_between(resume_start,resume_end)
        record('AUDIO-02',pause_progress and mute_end-mute_start>.3 and quiet<5 and resumed>100,'pause produces silence, resume produces sound, game keeps executing',f'mute_rms={quiet:.2f}, resumed_rms={resumed:.1f}, game_progress={pause_progress}')
        record('AUDIO-01',bool(blocks) and min(blocks)>100 and final['audio']>before['audio'] and final['ins']>before['ins'],'every 200ms active audio window is non-silent during game input',f'minimum_window_rms={min(blocks):.1f}, windows={len(blocks)}, rate={rate}, channels={channels}, audio_delta={final["audio"]-before["audio"]}')
        test_input_edges(out,record)
        test_pause_edges(out,record)
        test_audio_edges(out,record)
        test_track_edges(out,record)
        test_save_edges(out,record)
        test_guide_edges(out,record)
        test_reset_edges(out,record)
        test_resource_storm(out,record)
        if a.case is None:                     # unified run: exploration rides the shared session
            test_exploration(s,out,record)
        if a.case is None:                     # self-contained cases, each in its own process
            import subprocess
            for cid in ("SAVE-04","SOAK-01","AUDIO-03"):
                sub=out/("case-"+cid);sub.mkdir(parents=True,exist_ok=True)
                subprocess.run([sys.executable,str(ROOT/"scripts"/"test.py"),"--case",cid,"--output",str(sub)],cwd=str(ROOT),capture_output=True,text=True)
                try:rows=json.loads((sub/"results.json").read_text())
                except Exception:rows=[dict(id=cid,status="FAIL",command=f"python3 scripts/test.py --case {cid}",expected="case runs in its own QEMU session",actual="no results produced")]
                known={x["id"] for x in results}
                for r in rows:
                    if r["id"] not in known:results.append(r)
    except Exception as e:record(a.case or 'HARNESS',False,'QEMU test workflow completes',str(e))
    return summarize(out,results)
def test_audio_toggle(out, record):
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

        def settle(expect, limit=3.0):
            """The kernel applies the toggle on its next service pass: poll for it."""
            t0 = time.time()
            while time.time() - t0 < limit:
                if s.stats().get("playing") == expect:
                    return round(time.time() - t0, 2)
                time.sleep(.05)
            return None

        seq, waits = [], []
        for expect in (0, 1, 0):
            music_row()
            s.press("z")
            waits.append(settle(expect))
            seq.append(s.state()["audio_off"] & 1)
        music_row()
        s.press("z")
        final = settle(1) is not None and (s.state()["audio_off"] & 1) == 0
        ok = (seq == [1, 0, 1] and all(w is not None for w in waits) and final
              and s.stats()["fault"] == 0)
        record("AUDIO-03", ok,
               "three pause-menu toggles stop/start the music each time and end back on",
               f"audio_off={seq} settle={waits}s fault={s.stats()['fault']}")


def test_save_repeat(out, record):
    """SAVE-04: loading one slot twice restores the same session both times."""
    with Session(out) as s:
        s.until(lambda: "SELFTEST failures=" in s.log())
        s.until(lambda: s.stats().get("phase") == 0 and s.stats().get("ins", 0) > 100000)
        s.tap_to_phase("ret", 7)
        s.tap_to_phase("z", 8)
        s.tap_to_phase("ret", 1)

        def goto(target):
            cur = s.state()["menu_row"]
            for _ in range((target - cur) % 4):
                s.press("down")
            s.until(lambda: s.state()["menu_row"] == target)

        def open_pause():
            if s.state()["phase"] != 13:
                s.press("esc")
                s.until(lambda: s.state()["phase"] == 13)
            s.until(lambda: s.state()["menu_screen"] == 0)

        open_pause()
        goto(1)                                      # SAVE
        s.press("z")
        s.until(lambda: s.state()["menu_screen"] == 1)
        goto(2)                                      # slot 2
        s.press("z")
        s.until(lambda: s.state()["menu_screen"] == 0)
        summary = s.state()["save_slots_2"]

        def load_slot2():
            open_pause()
            goto(2)                                  # LOAD
            s.press("z")
            s.until(lambda: s.state()["menu_screen"] == 2)
            goto(2)                                  # slot 2
            s.press("z")
            s.until(lambda: s.state()["menu_screen"] == 0)
            s.press("z")                             # resume
            s.until(lambda: s.state()["phase"] == 1)
            return s.state()

        first = load_slot2()
        second = load_slot2()
        same = (first["score"] == second["score"] and first["energy"] == second["energy"]
                and first["seen"] == second["seen"] and first["region"] == second["region"])
        record("SAVE-04", (summary >> 31) == 1 and same and s.stats()["fault"] == 0,
               "one save slot loads twice with identical state and stays marked used",
               f"slot2={summary:#x} score={first['score']}/{second['score']} "
               f"energy={first['energy']}/{second['energy']} seen={first['seen']}/{second['seen']}")
    return None


def test_soak(out, record):
    """SOAK-01: one minute of pseudo-random input never wedges the kernel."""
    import random
    rng = random.Random(20251211)
    keys = ("up", "down", "left", "right", "z", "x", "b", "ret", "tab", "esc")
    with Session(out) as s:
        s.until(lambda: "SELFTEST failures=" in s.log())
        s.until(lambda: s.stats().get("phase") == 0 and s.stats().get("ins", 0) > 100000)
        s.tap_to_phase("ret", 7)                    # NEW WALK -> wardrobe -> map
        if s.state()["phase"] == 12:
            s.press("b")
            s.until(lambda: s.state()["phase"] == 7)
        base = s.stats().get("ins", 0)
        for i in range(240):
            s.key(rng.choice(keys), 25)
            if i % 40 == 39:                        # unwind back to a known page
                for _ in range(3):
                    s.press("b")
                    time.sleep(.15)
            time.sleep(.02)
        for _ in range(8):
            if s.state()["phase"] in (0, 7):
                break
            s.press("b")
            time.sleep(.3)
        st = s.stats()
        record("SOAK-01", st["fault"] == 0 and st.get("kq", 0) == 0
               and st.get("iq", 0) == 0 and st["ins"] > base + 1000000
               and s.state()["phase"] in (0, 1, 7),
               "240 random key events over a minute keep the kernel alive and the queues drained",
               f"phase={s.state()['phase']} ins={base}->{st['ins']} kq={st.get('kq')} "
               f"iq={st.get('iq')} fault={st['fault']}")

if __name__=='__main__':sys.exit(main())
