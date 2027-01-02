"""T40. Challenge the real summary CLI in a disposable copy; never write to a recorded run."""
import argparse,hashlib,json,shutil,subprocess,sys,tempfile
from pathlib import Path
root=Path(__file__).resolve().parents[2]
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('out',type=Path)
    out=p.parse_args().out.resolve()
    if out.is_relative_to(root) or not __debug__:p.error("请启用断言，在工程外指定新的输出目录")
    required=[root/f'tests/candidates/Q{i:02}.json' for i in range(1,39)]
    missing=[f.stem for f in required if not f.is_file()]
    if missing:p.error('请先完成这几个补测编号，'+', '.join(missing))
    out.mkdir(parents=True,exist_ok=False)
    def recorded():
        return {str(f.relative_to(root)):hashlib.sha256(f.read_bytes()).hexdigest()
                for f in (root/'tests').glob('*/*.json') if f.parent.name in ('results','photography','stories')}
    before=recorded()
    with tempfile.TemporaryDirectory() as tmp:
        t=Path(tmp)
        for d in ('src','docs','resources','scripts','tests/results','tests/photography','tests/stories'):
            shutil.copytree(root/d,t/d)
        for f in (root/'tests').iterdir():
            if f.is_file():shutil.copy2(f,t/'tests')
        (t/'build').mkdir()
        for f in ('inputs.json','kernel.elf','feather.gba','music.pcm','effects.pcm'):
            shutil.copy2(root/'build'/f,t/'build'/f)
        cand=t/'tests/candidates';cand.mkdir()
        rows=[]
        for f in required:
            shutil.copy2(f,cand/f.name)
            r=json.loads(f.read_text());assert r['id']==f.stem
            rows.append(r)
        def run(case,*args):
            r=subprocess.run([sys.executable,'-B',*args],cwd=t,capture_output=True,text=True,timeout=90)
            log=r.stdout+r.stderr;(out/(case+'.log')).write_text(log)
            return r.returncode,log
        status,text=run('regular','scripts/verify_results.py')
        assert status==0 and '245 IDs verified' in text,text
        def reject(name,entries,why):
            (cand/'results.json').write_text(json.dumps(entries,ensure_ascii=False))
            code,log=run(name,'scripts/verify_all.py','--summary')
            assert code!=0 and why in log and not (t/'tests/verification/index.json').exists(),log
            print(name,'PASS',log.strip()[-125:])
        reject('missing',rows,'missing: Q39, Q40')
        reject('duplicate',rows+[rows[-1]],'duplicate: Q38')
        reject('unexpected',rows+[{'id':'Q99'}],'unexpected: Q99')
        photo=t/'tests/photography/results.json'
        a=json.loads(photo.read_text());assert len(a)==10
        a[0],a[1]=a[1],a[0];photo.write_text(json.dumps(a))
        reject('wrong-order',rows,'wrong order')
        shutil.copy2(root/'tests/photography/results.json',photo)
        one=t/'tests/photography/CAM-01.json'
        b=json.loads(one.read_text());b['status']='FAIL' if b['status']=='PASS' else 'PASS'
        one.write_text(json.dumps(b))
        reject('mismatch',rows,'Summary and latest result differ for CAM-01')
    assert before==recorded()
    print('PASS 245+10+4+38 incomplete and four other rejected summaries. Source reports unchanged.')
if __name__=='__main__':main()
