"""Independent evidence, compatibility and package checks; never use player RAM."""
from pathlib import Path
import concurrent.futures, json, os, shutil, subprocess, sys, tempfile
from run import ROOT
from build_stamp import inputs,test_inputs,artifacts

def invoke(root,env,log,*args,fail=False):
    result=subprocess.run([sys.executable,*args],env=env,cwd=root,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=2200)
    log.write_text(result.stdout,encoding='utf8')
    assert bool(result.returncode)==fail,(args,result.returncode,result.stdout[-400:])
    return result.stdout

def q12(out):
    data=invoke(ROOT,os.environ,out/'challenge.log','scripts/verify_results.py','--challenge')
    rejected=[x for x in data.splitlines() if ' rejected:' in x]
    assert len(rejected)==7 and 'Originals untouched' in data
    # A rule-only session does not capture a display.
    invoke(ROOT,os.environ,out/'boot.log','scripts/test.py','--case','BOOT-01')
    invoke(ROOT,os.environ,out/'single.log','scripts/verify_results.py','--case','BOOT-01')
    return dict(summary='七种证据破坏均被拒绝，纯启动组无截图仍通过',checks=rejected)

def q39(out):
    results=[]
    with tempfile.TemporaryDirectory(prefix='feather-matrix-') as tmp:
        base=Path(tmp)
        old=base/'noble'
        env=dict(os.environ)
        v8=dict(env)
        if os.getenv('FEATHER_QEMU82'):
            binary=Path(os.environ['FEATHER_QEMU82']).resolve()
        else:
            for deb in (ROOT/'build/qa/apt82/pkgs').glob('*.deb'):
                subprocess.run(['dpkg-deb','-x',str(deb),str(old)],check=True)
            binary=old/'usr/bin/qemu-system-arm'
            libs=[p.parent for p in old.rglob('libfuse3.so.3*')]
            v8['LD_LIBRARY_PATH']=':'.join(map(str,libs))
            v8['QEMU_MODULE_DIR']=str(old/'usr/lib/x86_64-linux-gnu/qemu')
        if not binary.is_file():
            return {'_status':'BLOCKED','summary':'请把 FEATHER_QEMU82 指向独立的 QEMU 8.2 可执行文件'}
        (base/'bin').mkdir()
        (base/'bin/qemu-system-arm').symlink_to(binary)
        v8['PATH']=str(base/'bin')+':'+env['PATH']
        def matrix_entry(pair):
            kind,jobs=pair
            config=v8 if kind=='8.2' else env
            ver=subprocess.check_output(['qemu-system-arm','--version'],env=config,text=True).splitlines()[0]
            if kind=='8.2':assert 'version 8.2.' in ver,ver
            work=base/(kind+'-'+str(jobs));logs=out/work.name
            logs.mkdir(exist_ok=True)
            for name in [*inputs(ROOT),*test_inputs(ROOT),'scripts/verify_results.py']:
                (work/name).parent.mkdir(parents=True,exist_ok=True)
                shutil.copyfile(ROOT/name,work/name)
            invoke(work,config,logs/'build.log','scripts/build.py')
            assert artifacts(work)==artifacts(ROOT)
            invoke(work,config,logs/'single.log','scripts/test.py','--case','GBA-01')
            invoke(work,config,logs/'single-check.log','scripts/verify_results.py','--case','GBA-01')
            # Deliberately request an absent backend before the normal WAV run.
            err=subprocess.run(['qemu-system-arm','-M','versatilepb','-audiodev','missing,id=sound','-display','none'],
                               env=config,timeout=10,capture_output=True,text=True)
            assert err.returncode and err.stderr
            invoke(work,config,logs/'suite.log','scripts/test.py','--jobs',str(jobs))
            invoke(work,config,logs/'verified.log','scripts/verify_results.py')
            meta=json.loads((work/'tests/results/run.json').read_text())
            assert meta['passed']==meta['total'] and meta['qemu']==ver
            shutil.copyfile(work/'tests/results/results.json',logs/'results.json')
            return dict(version=ver,jobs=jobs,passed=meta['total'],seconds=meta['seconds'],backend_error=err.stderr[:160])
        # Separate the heavy three-worker pools. Otherwise the test itself
        # starves keyboard and audio sampling on smaller hosts.
        errors=[]
        for n in (1,3):
            with concurrent.futures.ThreadPoolExecutor(max_workers=2 if n==1 else 1) as pool:
                futures=[pool.submit(matrix_entry,(v,n)) for v in ['8.2','current']]
                for job in concurrent.futures.as_completed(futures):
                    try:results.append(job.result())
                    except Exception as exc:errors.append(str(exc))
        return dict(_status='FAIL' if errors else 'PASS',summary=f'{len(results)}/4 版本与并发组合通过',runs=results,failures=errors)

def q40(out):
    # Use a new package, do not overwrite the existing student submission.
    with tempfile.TemporaryDirectory() as d:
        base=Path(d)
        invoke(ROOT,os.environ,out/'pack.log','scripts/package.py','--student-id','524030910003','--name','王练文','--out-dir',str(base))
        archive=next(base.glob('*.zip'))
        invoke(ROOT,os.environ,out/'rebuild.log','scripts/check_reproduction.py',str(archive),'--jobs','3','--out-dir',str(out/'rebuild'))
        verified=json.loads((out/'rebuild/summary.json').read_text())
        assert verified['status']=='PASS'
        import zipfile
        with zipfile.ZipFile(archive) as z:
            assert not any(p.endswith(('.ram','saves.bin','.mp4')) for p in z.namelist())
        fail=invoke(ROOT,os.environ,out/'strict.log','scripts/package.py','--student-id','524030910003','--name','王练文','--out-dir',str(base),'--strict',fail=True)
        assert 'demo.mp4' in fail
        if not (ROOT/'demo.mp4').is_file():
            return dict(_status='PARTIAL',summary='开发包重建、245 项和缺片拒绝通过。待提供与当前构建相符的 MP4 及录制记录。',rebuild=verified)
        from verify_demo import verify
        clip=verify(ROOT)
        final=base/'with-video'
        invoke(ROOT,os.environ,out/'video-pack.log','scripts/package.py','--student-id','524030910003','--name','王练文','--out-dir',str(final),'--strict','--include-video')
        with zipfile.ZipFile(next(final.glob('*.zip'))) as z:
            files=[p for p in z.namelist() if p.endswith('/demo.mp4')]
            assert len(files)==1 and not any(p.endswith(('.ram','saves.bin')) for p in z.namelist())
            import hashlib
            assert hashlib.sha256(z.read(files[0])).hexdigest()==clip['sha256']
        reviewed=all(clip['review'].get(k) is True for k in ('original_audio','continuous_play','extensions','test_commands','author'))
        return dict(_status='PASS' if reviewed else 'PARTIAL',summary='开发包复建及带片包、音视频、版本核对通过。'+('已完成人工检查。' if reviewed else '待人工核对原声、连续操作、扩展、命令和署名。'),rebuild=verified,video=clip)
