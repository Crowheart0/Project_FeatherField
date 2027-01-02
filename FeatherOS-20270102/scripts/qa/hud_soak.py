"""Two identical wall-time keyboard routes with F10 off/on. No video capture."""
from pathlib import Path
import argparse,array,json,sys,tempfile,time,wave,math,hashlib,shutil
sys.path.insert(0,str(Path.cwd()/'scripts'))
from build_stamp import current,artifacts
from qemu_session import Session
from device_audit import ready,capture
from qa.longchecks import stats,save_logs
from qa.device import snap
def meter(path):
    scores=[]
    with wave.open(str(path),'rb') as w:
        n=w.getframerate()//5
        assert w.getsampwidth()==2 and w.getnchannels()==2
        while (raw:=w.readframes(n)) and len(raw)==n*4:
            a=array.array('h',raw)[::2]
            scores.append(round(math.sqrt(sum(x*x for x in a)/len(a)),2))
    body=scores[15:-5]
    assert len(body)>10
    return dict(nonstartup_windows=len(body),silent=sum(v==0 for v in body),min_rms=min(body))
def summary(data):
    seq=sorted(data);return {k:round(1000*v,1) for k,v in [('p50',seq[len(seq)//2]),('p95',seq[int(.95*len(seq))]),('max',seq[-1])]}
def exercise(hud,seconds,folder):
    folder.mkdir()
    with tempfile.TemporaryDirectory() as d:
        temp=Path(d)
        with Session(temp) as s:
            ready(s);s.start_field()
            def strip(name):
                img=capture(s,name);img.save(folder/(name+'.png'))
                return hashlib.sha256(img.crop((20,462,620,471)).tobytes()).hexdigest()
            def toggle():
                n=s.log().count('EVENT MONITOR')
                s.key('f10',80);s.until(lambda:s.log().count('EVENT MONITOR')>n)
                time.sleep(.52)
            blank=strip('off')
            if hud:toggle()
            start=last=time.monotonic()
            seen=s.state()['render_seq']
            marks=[];gaps=[];latency=[];publications=0
            def sample():
                nonlocal seen,last,publications
                st=s.state();now=time.monotonic()
                if st['render_seq']!=seen:
                    gaps.append(now-last);last=now;seen=st['render_seq'];publications+=1
                return st
            def wait_until(at):
                while time.monotonic()<at:sample();time.sleep(.04)
            for cycle in range(math.ceil(seconds/10)):
                wait_until(start+10*cycle)
                assert sample()['phase']==1
                snap(s);wait_until(time.monotonic()+.3)
                for key,phase in [('tab',3),('right',3),('left',3),('tab',1)]:
                    old=sample()['input_count'];now=time.monotonic();s.key(key,130)
                    while sample()['input_count']==old:
                        assert time.monotonic()-now<4,('no input',cycle,key)
                        time.sleep(.012)
                    latency.append(time.monotonic()-now)
                    wait_until(max(time.monotonic()+.4,now+.6))
                    assert sample()['phase']==phase,(cycle,key,s.state()['phase'])
                snap(s,True);wait_until(time.monotonic()+.45)
                assert sample()['phase']==1
                if cycle%6==0:marks.append(strip('minute-'+str(cycle//6)))
                if cycle%12==0:print('HUD',hud,cycle,len(latency),flush=True)
            wait_until(start+seconds)
            elapsed=time.monotonic()-start
            marks.append(strip('end'))
            if hud:toggle()
            clean=strip('closed')==blank
        save_logs(temp,folder)
        serial=list(stats((folder/'serial.log').read_text()))
        report=dict(monitor=bool(hud),seconds=round(elapsed,2),inputs=len(latency),cycles=cycle+1,
            sampled_seq_changes=publications,observed_change_gap_ms=summary(gaps),input_ms=summary(latency),
            audio=meter(temp/'audio.wav'),serial_rows=len(serial),faults=sum(v['fault']!=0 for v in serial),
            blank_restored=clean,unique_strips=len(set(marks)),last=serial[-1])
        (folder/'summary.json').write_text(json.dumps(report,indent=2))
        print(report,flush=True)
        assert not report['faults'] and not report['audio']['silent'] and clean
        assert (len(set(marks))==len(marks) and blank not in marks) if hud else set(marks)=={blank}
        return report
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('out',type=Path);ap.add_argument('--seconds',type=int,default=600)
    a=ap.parse_args()
    assert __debug__ and a.seconds>=10 and a.seconds%10==0 and current(Path.cwd())
    a.out.mkdir(parents=True,exist_ok=False)
    rows=[exercise(hud,a.seconds,a.out/str(hud)) for hud in [0,1]]
    assert rows[0]['inputs']==rows[1]['inputs'] and current(Path.cwd())
    (a.out/'summary.json').write_text(json.dumps(dict(build=artifacts(Path.cwd()),runs=rows),indent=2))
    print('PASS F10 off/on; game-published frames sampled, not display timings.')
if __name__=='__main__':main()
