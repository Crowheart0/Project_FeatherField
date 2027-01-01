#!/usr/bin/env python3
"""Record real QEMU frames and its WAV device output. No replacement soundtrack."""
import argparse, hashlib, json, shutil, subprocess, sys, tempfile, time, wave
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from qemu_session import Session, ROOT

# Timeline tuned to the current onboarding flow: title -> outfitter -> handbook
# -> map -> six-step guide talk -> survey. The autopilot below completes every
# focus/framing phase the script enters. Re-verify before an official recording.
EVENTS=[(10,'ret'),(12,'ret'),(14,'ret'),            # wardrobe, handbook, map
        (17,'right'),(19,'z'),                        # step to Mei and start talking
        (21,'z'),(23,'z'),(25,'z'),(27,'z'),(29,'z'),(31,'z'),  # six talk steps -> survey
        (36,'z'),                                      # first watch (autopilot finishes it)
        (43,'down'),(47,'z'),                          # pick another bird and watch
        (53,'right'),(58,'z'),                         # change habitat and watch
        (64,'x'),(70,'down'),(75,'z'),                 # day 2 and another watch
        (81,'f5'),(87,'up'),(91,'z'),(97,'f9'),        # snapshot save / observe / restore
        (103,'shift_r'),(111,'shift_r'),               # atlas open and close
        (117,'left'),(121,'down'),(125,'z'),           # back to woodland, last watch
        (131,'p'),(137,'right'),(143,'p'),             # mute music, keep playing, resume
        (149,'x'),(155,'x'),(162,'ret')]               # day 3, results, replay
CHAPTERS=[(0,'01 / BOOT & SELF-TEST', ['Original ARM bare-metal kernel','Ubuntu / QEMU 10.2.1','ARM926 + VersatilePB','No Linux guest, no external player']),
          (10,'02 / OUTFIT & BIRDWATCHING', ['Enter: outfitter, then the handbook','Walk to the guide and talk','Z opens the viewfinder','Shoot before the bird escapes']),
          (52,'03 / RESOURCE LIMITS', ['Travel and alert increase costs','Three focus misses cost one energy','X advances the day outside focus','Some observations have time windows']),
          (78,'04 / RAM SNAPSHOT', ['F5 saves VM CPU + memory','Observe another species','F9 restores the earlier score','Music continues independently']),
          (100,'05 / FIELD JOURNAL', ['Right Shift opens the journal','Original bird art and landscapes','No commercial game assets','The same .gba also runs in mGBA']),
          (128,'06 / INDEPENDENT AUDIO', ['P pauses kernel music','Game input stays responsive','P resumes the same PCM stream','This sound comes from QEMU']),
          (146,'07 / TESTS & ENDING', ['Automated tests run alongside','Results on the right are live','Three days lead to a final score','Enter starts a new expedition'])]

def main():
    p=argparse.ArgumentParser();p.add_argument('--seconds',type=float,default=182);p.add_argument('--author',default='524030910003 王练文');a=p.parse_args()
    out=ROOT/'tests/demo';out.mkdir(parents=True,exist_ok=True)
    fontpath='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
    fonts={n:ImageFont.truetype(fontpath,n) for n in [13,15,18,23,30]}
    manifest=[];testproc=None;testout=None
    with tempfile.TemporaryDirectory(prefix='feather-frames-') as temporary:
        frames=Path(temporary)
        with Session(out) as s:
            start=time.monotonic();index=0;event_index=0;next_capture=start;last_lock=0;last_entry=0
            while time.monotonic()-start<a.seconds:
                now=time.monotonic();elapsed=now-start
                while event_index<len(EVENTS) and elapsed>=EVENTS[event_index][0]:
                    key=EVENTS[event_index][1];s.key(key,300);event_index+=1
                    if key=='z':last_entry=now
                if elapsed>10 and now-last_entry>.4 and now-last_lock>.3:
                    state=s.state()
                    if state['phase']==6:
                        s.key(s.framing_key(state),120);last_lock=now
                    elif state['phase']==4:
                        lo,hi=s.focus_target(state)
                        if lo+1<=state['focus_pos']<hi-1:
                            s.key('z',80);last_lock=now
                if now<next_capture:time.sleep(min(next_capture-now,.03));continue
                raw=s.runtime/'frame.ppm';s.qmp('screendump',filename=str(raw))
                game=Image.open(raw).convert('RGB');stamp=time.monotonic()-start
                canvas=Image.new('RGB',(1280,720),'#e8e6cf');draw=ImageDraw.Draw(canvas)
                draw.rectangle((0,0,1280,94),fill='#193b36')
                draw.text((28,17),'FEATHER FIELD / FEATHER OS',font=fonts[30],fill='#e8e6cf')
                draw.text((29,59),a.author,font=fonts[15],fill='#b8c9a5')
                draw.text((1005,25),f'LIVE QEMU   {int(stamp):03d}s',font=fonts[18],fill='#e8e6cf')
                canvas.paste(game.resize((768,576),Image.Resampling.NEAREST),(22,118))
                draw.rectangle((810,118,1258,694),fill='#f7f5e6')
                chapter=max((x for x in CHAPTERS if x[0]<=stamp),key=lambda x:x[0])
                draw.text((830,137),chapter[1],font=fonts[23],fill='#193b36')
                for i,line in enumerate(chapter[2]):draw.text((830,184+i*29),line,font=fonts[18],fill='#43594a')
                stats=s.stats();draw.line((830,314,1238,314),fill='#bcc4aa',width=2)
                draw.text((830,328),'LIVE DEVICE COUNTERS',font=fonts[18],fill='#193b36')
                values=[f'ARM instructions   {stats.get("ins",0):,}',f'PCM frames sent    {stats.get("audio",0):,}',
                        f'Kernel iterations  {stats.get("loops",0):,}',f'Music              {"ON" if stats.get("playing",1) else "PAUSED"}']
                for i,line in enumerate(values):draw.text((830,362+i*24),line,font=fonts[15],fill='#43594a')
                if testproc is not None:
                    log=(frames/'live-tests.log').read_text(errors='replace')
                    rows=[x.split(' {')[0].split(' TEST ')[0] for x in log.splitlines() if 'PASS' in x or 'FAIL' in x]
                    draw.text((830,474),'$ python3 scripts/test.py',font=fonts[15],fill='#193b36')
                    for i,line in enumerate(rows[-8:]):draw.text((830,502+i*21),line[:47],font=fonts[13],fill='#43594a')
                else:
                    rows=[x for x in s.log().splitlines() if x.startswith('TEST ') or x.startswith('SELFTEST')]
                    draw.text((830,474),'KERNEL BOOT TESTS / SERIAL',font=fonts[15],fill='#193b36')
                    for i,line in enumerate(rows[-8:]):draw.text((830,502+i*21),line,font=fonts[13],fill='#43594a')
                name=f'frame-{index:05d}.png';canvas.save(frames/name)
                manifest.append({'frame':name,'wall_seconds':round(stamp,4),'audio_seconds':round(s.audio_time(),4),'stats':stats})
                if index in [100,200,400,600,810]:canvas.save(out/f'preview-{index}.png')
                index+=1;next_capture=start+index/5
                if index%150==0:print(f'Recorded {stamp:.1f}s / {a.seconds:.0f}s',flush=True)
        with wave.open(str(out/'audio.wav')) as w:audio_seconds=w.getnframes()/w.getframerate()
        duration=manifest[-1]['wall_seconds'];drift=duration-audio_seconds
        if abs(drift)>1.0:raise RuntimeError(f'Audio/video duration mismatch: {drift:.3f}s; keep raw evidence and retry')
        # Preserve capture intervals; no speed-up, frame replacement, or audio synthesis.
        concat=frames/'frames.txt';lines=[]
        for i,frame in enumerate(manifest):
            lines.append(f"file '{frame['frame']}'")
            delta=(manifest[i+1]['wall_seconds']-frame['wall_seconds']) if i+1<len(manifest) else .2
            lines.append(f'duration {delta:.6f}')
        lines.append(f"file '{manifest[-1]['frame']}'");concat.write_text('\n'.join(lines)+'\n')
        subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',str(concat),
                        '-i',str(out/'audio.wav'),'-c:v','libx264','-preset','fast','-crf','20','-pix_fmt','yuv420p',
                        '-c:a','aac','-b:a','160k','-movflags','+faststart','-shortest',str(ROOT/'demo.mp4')],check=True)
        evidence={'source':'QEMU screendump + same session PL041 WAV backend','author':a.author,'duration':duration,
                  'audio_duration':audio_seconds,'drift_seconds':drift,'frames':manifest,
                  'kernel_sha256':hashlib.sha256((ROOT/'build/kernel.elf').read_bytes()).hexdigest(),
                  'rom_sha256':hashlib.sha256((ROOT/'build/feather.gba').read_bytes()).hexdigest(),
                  'audio_sha256':hashlib.sha256((out/'audio.wav').read_bytes()).hexdigest()}
        (out/'manifest.json').write_text(json.dumps(evidence,indent=2))
        print(f'Created demo.mp4: video={duration:.2f}s, actual QEMU audio={audio_seconds:.2f}s, drift={drift:.3f}s')
if __name__=='__main__':main()
