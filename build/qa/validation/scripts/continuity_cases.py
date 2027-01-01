"""Observe device output while real PL050 input changes game state."""
import array
import json
from pathlib import Path
import sys
import tempfile
import time
import wave
from device_audit import ready, capture, fresh_stats
from fieldbook_cases import dock
from qemu_session import ROOT, Session
from upgrade_cases import previous_disk, title_load, import_slot


def identify(wav, frame, reference):
    # QEMU converts 22.05 kHz mono to 44.1 kHz stereo, interpolating alternate
    # frames. Test both phases. Round off 1 LSB of mixer conversion error.
    wav.setpos(frame)
    pcm=array.array('h',wav.readframes(16384))
    if sys.byteorder!='little':
        pcm.byteswap()
    assert len(pcm)==32768 and pcm[::2]==pcm[1::2]
    matches=[]
    for phase in (0,2):
        raw=bytes(round(x/256)&255 for x in pcm[phase::4])
        for i in range(0,len(raw),512):
            sample=raw[i:i+512]
            if len(set(sample))<3:continue
            where=reference.find(sample)
            if where>=0:matches.append((i,where))
    return matches


def test_score_identity(out,record):
    """Check the actual waveform, not just track numbers or nonzero energy."""
    from import_music import load_pcm
    from compose_region_music import TRACKS
    with tempfile.TemporaryDirectory() as folder:
        path=Path(folder)/'music.ram'
        previous_disk(path)
        windows={}
        with Session(out,path) as s:
            ready(s)
            s.key('m',80)
            s.until(lambda:s.state()['audio_off']==2)
            def sample(track):
                s.until(lambda:s.stats()['track']==track)
                first=fresh_stats(s)
                t=round(s.audio_time()*44100)
                last=fresh_stats(s)
                assert first['track']==last['track']==track and last['ins']>first['ins']
                assert last['audio']>first['audio'] and last['playing']==1 and s.state()['audio_off']==2
                windows[track]=t
            sample(0)
            title_load(s)
            import_slot(s,0)
            sample(4)
            s.tap_to_phase('a',8)
            s.tap_to_phase('a',18)
            s.tap_to_phase('a',7)
            sample(6)
            for m in (0,3,6):
                s.travel(m)
                sample(1+m//3)
            s.travel(0)
            dock(s)
            s.tap_to_phase('a',14)
            sample(5)
    matches={}
    with wave.open(str(out/'audio.wav')) as w:
        assert (w.getframerate(),w.getnchannels(),w.getsampwidth())==(44100,2,2)
        for track,frame in windows.items():
            src=load_pcm(ROOT/'resources/music'/TRACKS[track])
            ref=bytes(min(127,(v+128)//256)&255 for v in src)
            matches[track]=identify(w,frame,ref)
    (out/'matches.json').write_text(json.dumps(dict(windows=windows,matches=matches),indent=2))
    # At least 12 independent 512-sample blocks match each intended track
    # exactly. Allow for a capture boundary or short host scheduling stall.
    counts={k:len({i for i,_ in v}) for k,v in matches.items()}
    record('AUDIO-08',set(counts)==set(range(7)) and min(counts.values())>=12,
           'seven independent waveform comparisons',f'512-sample matches per track (16 blocks each)={counts}')


def test_bookmarks(out,record):
    with Session(out) as s:
        ready(s)
        s.tap_to_phase('ret',7)
        s.tap_to_phase('a',8)
        s.press('a')
        s.press('a')
        s.press('right')
        before=s.state()
        assert before['guide_step']==2 and before['reply']==1
        def save():
            count=s.log().count('EVENT SNAPSHOT SAVED')
            s.key('f5',80)
            s.until(lambda:s.log().count('EVENT SNAPSHOT SAVED')>count)
            time.sleep(.12)
        def restore():
            count=s.log().count('EVENT SNAPSHOT RESTORED')
            s.key('f9',80)
            s.until(lambda:s.log().count('EVENT SNAPSHOT RESTORED')>count)
            time.sleep(.15)
            return s.state()
        save()
        s.press('left')
        s.press('a')
        assert not s.state()['branch'] and s.state()['guide_step']==3
        s.key('p',80)
        s.until(lambda:s.state()['audio_off']==1)
        s.key('m',80)
        s.until(lambda:s.state()['audio_off']==3)
        restored=restore()
        capture(s,'restored-reply')
        assert all(before[k]==restored[k] for k in ('region','phase','guide_step','reply','branch','guide_seen'))
        for _ in range(4):s.press('a')
        chosen=s.state()
        record('SNAP-07',restored['audio_off']==3 and chosen['phase']==1 and chosen['guide_seen']==1
               and (chosen['habitat'],chosen['selection'])==(1,1) and not chosen['seen'],
               'restore NPC selection, not audio switches',
               f"page={restored['guide_step']}, reply={restored['reply']}, mute={restored['audio_off']}, target={chosen['habitat']*3+chosen['selection']}")
        s.tap_to_phase('esc',13)
        for _ in range(3):s.press('down')
        s.tap_to_phase('a',11)
        s.press('down')
        s.press('right')
        assert s.state()['hair']==1
        save()
        s.press('right')
        assert s.state()['hair']==2
        s.key('m',80)
        s.until(lambda:s.state()['audio_off']==1)
        check=restore()
        capture(s,'restored-outfit')
        s.tap_to_phase('a',13)
        s.tap_to_phase('b',1)
        final=s.state()
        record('SNAP-08',check['phase']==11 and check['menu_screen']==8 and check['wardrobe_row']==1
               and check['audio_off']==1 and check['hair']==final['hair']==1 and final['phase']==1
               and final['energy']==9 and final['seen']==0 and final['guide_seen']==1,
               'nested wardrobe restore',f"row={check['wardrobe_row']}, hair=1->2->{final['hair']}, mute={check['audio_off']}, phase={final['phase']}")

