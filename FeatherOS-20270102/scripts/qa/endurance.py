"""T76. A single cold QEMU boot in wall time, then a fresh boot to verify the saved slot.
Run identically on WSL and native Linux. Samples are guest publications, not panel refreshes.
"""
import argparse,sys,json,time,tempfile,threading,platform,subprocess,hashlib,struct,wave,os,shutil
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from qa.journey import route_data,steps,photograph,tap
from qa.device import snap
from qa.camera import album
from qa.longchecks import stats,save_logs
from fieldbook_cases import menu,done,slot_bytes
from upgrade_cases import title_load
from build_stamp import current,artifacts
from device_audit import ready,capture
from qemu_session import Session,ROOT
class Machine(Session):
    def __init__(self,*args,**kwargs):
        self.lock=threading.RLock()
        super().__init__(*args,**kwargs)
    def qmp(self,*args,**kwargs):
        with self.lock:return super().qmp(*args,**kwargs)
def summary(v):
    a=sorted(v)
    if not a:return {}
    return dict(n=len(a),p50=a[len(a)//2],p95=a[int(.95*len(a))],maximum=a[-1])
def monitor(s,stop,out):
    dest=s.runtime/'monitor.bin'
    fields=list(s.state());index=fields.index('render_seq')
    last=None;last_t=None;marks=[];next_tick=600;high=0;errors=[]
    def observe():
        nonlocal last,last_t,marks,next_tick,high
        try:
            with (out/'samples.csv').open('x') as fp:
                print('elapsed_s,phase,render_seq,inputs,qemu_hwm_kib,wav_bytes',file=fp)
                while not stop.is_set():
                    s.qmp('pmemsave',val=s.state_address,size=4*(index+1),filename=str(dest))
                    v=struct.unpack('<%dI'%(index+1),dest.read_bytes())
                    now=time.monotonic()-s.started
                    if last!=v[index]:
                        if last_t is not None:marks.append(round((now-last_t)*1000,2))
                        last,last_t=v[index],now
                    with open(f'/proc/{s.proc.pid}/status') as f:
                        high=max(high,int(next(l for l in f if l.startswith('VmHWM:')).split()[1]))
                    print(round(now,4),v[1],v[index],v[12],high,s.wav.stat().st_size,sep=',',file=fp)
                    if now>=next_tick:
                        fp.flush()
                        item=dict(elapsed_s=round(now,2),max_rss_kib=high,observed_publication_gap_ms=summary(marks),phase=v[1],wav_bytes=s.wav.stat().st_size)
                        (out/('mark-%04d.json'%next_tick)).write_text(json.dumps(item))
                        print(item,flush=True);next_tick+=600;marks=[]
                    stop.wait(.045)
        except Exception as e:errors.append(repr(e))
    th=threading.Thread(target=observe,daemon=True);th.start()
    return th,errors
def travel(s,out,temp):
    data=route_data(temp);history=[];log=out/'journey.json'
    s.tap_to_phase('ret',7)
    for m in range(12):
        st=s.state()
        assert st['map_book']==st['region']==st['unlocked']==m and not st['assist']
        s.tap_to_phase('a',8);s.tap_to_phase('ret',1)
        goal,boss=data[m][:2]
        # Only one copy of each required local slot. Avoid dusk-only
        # birds except for the mandatory bosses.
        slots=([boss] if boss!=9 else [])+[0,3,6,1,4,7]
        for slot in slots[:goal]:
            photograph(s,slot,data[m][3+slot] if slot==boss else 0,slot==boss,m==11 and slot==boss,data[m])
        assert s.state()['cleared_mask']==(2<<m)-1
        s.tap_to_phase('tab',3);s.press('b')
        if m==11:
            s.until(lambda:s.state()['phase'] in (7,20));time.sleep(.35)
            if s.state()['phase']==20:s.press('a')
        s.until(lambda:s.state()['phase']==7,timeout=18)
        s.tap_to_phase('a',8)
        for _ in range(8):tap(s,'a')
        s.until(lambda:s.state()['phase']==18)
        s.tap_to_phase('a',7);s.tap_to_phase('a',8)
        for _ in range(7):tap(s,'a')
        s.until(lambda:s.state()['phase']==1)
        s.tap_to_phase('tab',3);s.tap_to_phase('b',7)
        st=s.state()
        assert st['crew']==st['reward_flags']==(2<<m)-1 and not st['assist']
        s.until(lambda:s.stats()['track']==(6 if m==11 else 4 if m==6 else 1+m//3))
        entry={k:st[k] for k in ['map_book','crew','reward_flags','boss_mask','unlocked','cleared_mask','assist','record_count']}
        entry['track']=s.stats()['track']
        print('station',m,time.monotonic()-s.started,flush=True);history.append(entry);log.write_text(json.dumps(history,indent=2))
        capture(s,f'station-{m}').save(out/f'station-{m}.png')
        for key in steps(st,data[m]):s.walk(key)

    assert s.state()['phase']==21 and s.state()['boss_mask']==0x924
    s.tap_to_phase('a',14);s.tap_to_phase('a',7)
    return history
def repeat(s,out,seconds):
    checkpoint=s.state()
    assert checkpoint['phase']==7
    snap(s);time.sleep(.35)
    times=[];loops=0
    with (out/'loop.jsonl').open('x') as log:
        while True:
            if loops:
                snap(s,True);time.sleep(.42)
                assert s.state()['phase']==7
            s.tap_to_phase('a',8);s.tap_to_phase('ret',15)
            for day in (1,2,3):
                endtime=time.monotonic()+14
                while time.monotonic()<endtime:
                    st=s.state()
                    if st['sea_count'] or st['sea_day']!=day:break
                    # Give the renderer a chance to finish the last plate.
                    # An early key retry can queue two independent B edges.
                    if any(st[f'flock_{i}_state']==0 and 82*16<=st[f'flock_{i}_x']<=158*16 for i in range(6)):
                        s.key('a',75);time.sleep(.23)
                    else:time.sleep(.045)
                st=s.state()
                assert st['sea_count'] and st['sea_day']==day,(day,st['sea_day'],st['sea_count'])
                s.key('b',100)
                s.until(lambda:s.state()['sea_day']==day+1,timeout=6)
                time.sleep(.15)
            s.until(lambda:s.state()['phase']==2)
            st=s.state()
            assert st['productive_legs']==3 and st['sea_gift'] and st['cleared_mask']==8191 and not st['assist']

            if not loops:capture(s,'return').save(out/'return.png')
            s.tap_to_phase('b',7);album(s);s.press('ret');s.press('tab')
            if not loops:capture(s,'album').save(out/'album.png')
            for key in ['left','right']*3:
                old=s.state()['input_count'];t=time.monotonic();s.key(key,85)
                s.until(lambda:s.state()['input_count']!=old,timeout=4)
                times.append(round((time.monotonic()-t)*1000,2))
                time.sleep(.36)
            s.press('b');s.tap_to_phase('b',3);s.tap_to_phase('b',7)
            loops+=1;elapsed=time.monotonic()-s.started
            print(json.dumps(dict(seconds=round(elapsed,3),loop=loops,inputs_ms=times[-6:],legs=st['productive_legs'],records=st['record_count'])),file=log,flush=True)
            if elapsed>=seconds+1:break
            time.sleep(2)
    return loops,summary(times)
def audio(wav):
    # Scan full stereo PCM for exact 200-ms zero blocks. Ignore no interior gaps.
    with wave.open(str(wav),'rb') as w:
        hz=w.getframerate();assert w.getnchannels()==2 and w.getsampwidth()==2
        zeros=[];n=hz//5;blank=bytes(n*4);i=0
        while len(buf:=w.readframes(n))==len(blank):
            if buf==blank:zeros.append(round(i/5,1))
            i+=1
        return dict(duration=w.getnframes()/hz,windows=i,zero_s=zeros)
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('out',type=Path);p.add_argument('--seconds',type=int,default=7200)
    a=p.parse_args();out=a.out.resolve()
    assert __debug__ and current(ROOT) and not out.is_relative_to(ROOT) and a.seconds>0
    out.mkdir(parents=True,exist_ok=False)
    status=dict(platform=platform.platform(),qemu=subprocess.check_output(['qemu-system-arm','--version'],text=True).splitlines()[0],build=artifacts(ROOT),target=a.seconds)
    (out/'start.json').write_text(json.dumps(status,indent=2))
    with tempfile.TemporaryDirectory() as d:
        temp=Path(d);disk=temp/'endurance.ram';work=temp/'live'
        try:
            with Machine(work,disk) as s:
                ready(s);stop=threading.Event();thread,errors=monitor(s,stop,out)
                try:
                    travel(s,out,temp)
                    status['loops'],status['album_input_ms']=repeat(s,out,a.seconds)
                    checkpoint={k:s.state()[k] for k in ['record_count','last_id','last_points','boss_mask','crew','cleared_mask','atlas_seen','reward_flags']}
                    menu(s,1);s.press('a');done(s)
                    status.update(checkpoint=checkpoint,wall_s=time.monotonic()-s.started,events=len(s.events))
                finally:stop.set();thread.join(12)
                assert not thread.is_alive() and not errors,errors
        finally:save_logs(work,out)
        before=slot_bytes(disk)
        with Session(temp/'restart',disk) as s:
            title_load(s);s.press('a');done(s);s.tap_to_phase('a',7)
            assert all(s.state()[k]==v for k,v in checkpoint.items())
            capture(s,'restored').save(out/'restored.png')
            assert before==slot_bytes(disk) and not s.stats()['fault']
        (out/'restart').mkdir();save_logs(temp/'restart',out/'restart')
        rows=list(stats((out/'serial.log').read_text()))
        status.update(audio=audio(work/'audio.wav'),stats=len(rows),faults=sum(bool(r['fault']) for r in rows),
                      last=rows[-1],slot_sha256=hashlib.sha256(before).hexdigest(),restart=True)
        assert current(ROOT) and artifacts(ROOT)==status['build']
        (out/'metrics.json').write_text(json.dumps(status,indent=2))
        assert status['wall_s']>=a.seconds and not status['faults']
        assert status['audio']['duration']>=.98*a.seconds and not [v for v in status['audio']['zero_s'] if v>2]
        status['result']='PASS' if a.seconds>=7200 else 'SMOKE'
        (out/'result.json').write_text(json.dumps(status,indent=2));print(status)
if __name__=='__main__':main()
