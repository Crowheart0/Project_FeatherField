"""PL041 capture of seven real tracks, two wraps, and separate mixer switches."""
import array,json,math,time,tempfile,wave
from pathlib import Path
from device_audit import ready,fresh_stats
from upgrade_cases import previous_disk,title_load,import_slot
from qemu_session import Session
from fieldbook_cases import dock
from qa.longchecks import save_logs

def q35(out):
    with tempfile.TemporaryDirectory() as d:
        p=Path(d)/'album.ram';previous_disk(p)
        src=Path(d)/'audio'
        observations={}
        def toggle(k):
            off=s.state()['audio_off'];s.key(k,65)
            s.until(lambda:s.state()['audio_off']==(off^(1 if k=='p' else 2)))
            time.sleep(.4)
        def measure(track):
            s.until(lambda:s.stats()['track']==track)
            assert s.state()['audio_off']==2
            last=fresh_stats(s)
            start=s.audio_time()
            wraps=[]
            while len(wraps)<2:
                assert s.audio_time()-start<100,(track,wraps)
                st=fresh_stats(s)
                assert st['track']==track and st['playing'] and not st['fault'] and st['audio']>last['audio']
                if st['trackpos']<last['trackpos']:wraps.append(s.audio_time()-st['trackpos']/22050)
                last=st
            time.sleep(.45)
            obs={'solo':[start,s.audio_time()],'wraps':wraps}
            toggle('m')
            for mode in ['mix','effects','mute','resume']:
                if mode=='effects':toggle('p')
                if mode=='mute':toggle('m')
                if mode=='resume':toggle('p')
                t=s.audio_time()
                s.press('esc')
                s.until(lambda:s.state()['phase']==13 and s.state()['menu_screen']==0)
                s.press('down');s.press('b');time.sleep(.45)
                obs[mode]=[t,s.audio_time()]
                assert s.stats()['track']==track
            observations[track]=obs
            (out/'segments.json').write_text(json.dumps(observations,indent=2))
        try:
            with Session(src,p) as s:
                ready(s);toggle('m');measure(0)
                title_load(s);import_slot(s,0);measure(4)
                s.tap_to_phase('a',8);s.tap_to_phase('a',18);s.tap_to_phase('a',7);measure(6)
                for m in (0,3,6):
                    s.travel(m);measure(1+m//3)
                s.travel(0);dock(s);s.tap_to_phase('a',14);measure(5)
        finally:save_logs(src,out)
        with wave.open(str(src/'audio.wav'),'rb') as wav:
            assert wav.getframerate()==44100 and wav.getnchannels()==2 and wav.getsampwidth()==2
            def read(t,n):
                wav.setpos(round(t*44100))
                raw=wav.readframes(n)
                assert len(raw)==4*n
                return array.array('h',raw)[::2]
            def rms(a):return round(math.sqrt(sum(v*v for v in a)/len(a)),2)
            for i,obs in observations.items():
                a,b=obs['solo']
                levels=[rms(read(a+j*.2,8820)) for j in range(int((b-a)*5))]
                obs['windows']=len(levels);obs['minimum']=min(levels)
                obs['peak']=[max(map(abs,read(t-.15,13230))) for t in obs['wraps']]
                obs['rms']={k:rms(read(obs[k][0],int((obs[k][1]-obs[k][0])*44100))) for k in ('mix','effects','mute','resume')}
                assert min(levels)>0 and max(obs['peak'])<32767 and obs['rms']['mute']==0 and all(obs['rms'][k]>0 for k in ('mix','effects','resume')),(i,obs)
    assert sorted(observations)==list(range(7))
    return dict(summary='七曲各回绕两次，逐段核对独奏、混合、全静音和恢复录音',tracks=observations)
