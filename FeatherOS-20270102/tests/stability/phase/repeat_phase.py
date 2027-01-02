#!/usr/bin/python3
"""T05 主槽中途 F5→F9 补测。先后运行有调试断点和完全不停机的对照，每种三次。"""
import argparse
import json
from pathlib import Path
import shutil
import tempfile
import time
import traceback
import save_phase as p

def uninterrupted(path,out,row):
    before=p.bg.banks(path)
    order=('f5','f9')
    with p.session(out/'keys',path) as s:
        p.overwrite(s,p.SLOT)
        p.wait_screen(s,10)
        p.snap(s)
        time.sleep(.26)
        p.check(p.events(s)==[p.EVENT['f5']],'前一份快照未建立')
        stamp=len(p.ps2(s))
        s.set_keys({'ret'},True)
        # This comparison uses neither the QEMU debug stub nor a stop command.
        # Observe the existing commit word from the shared file on either side
        # of QMP input. Never modify the live disk or any CPU register.
        deadline=time.monotonic()+3
        with path.open('rb',buffering=0) as disk:
            def mark():
                disk.seek(p.PRIMARY)
                return p.word(disk.read(4))
            while time.monotonic()<deadline and mark()!=0:time.sleep(.0003)
            row['before_keys']=mark()
            p.check(row['before_keys']==0,'未捕获主槽失效区间')
            s.set_keys(set(order),True)
            raw=p.ps2(s)[stamp:]
            row['after_keys']=mark()
            row['codes']=raw
            p.check(row['after_keys']==0 and raw==[0x5a,0x03,0x01],'热键未在发布前到达设备')
        s.until(lambda:len(p.events(s))>=3,timeout=8)
        s.set_keys({'ret','f5','f9'},False)
        s.until(lambda:not any(s.stats().get(k,1) for k in ('kmask','iq','kq')))
        row['events']=p.events(s)
        p.check(row['events']==[p.EVENT['f5'],p.EVENT['f5'],p.EVENT['f9']],row['events'])
        # Screen 6 is a pending save-list refresh after F9. Wait for guest
        # tick and rendering completion rather than sampling the UART edge.
        row['at_uart']=p.fields(s)
        def idle():
            v=s.state()
            return v['phase']==13 and v['menu_screen'] in (0,1) and not v['render_busy'] and not v['save_request']
        s.until(idle,timeout=5)
        time.sleep(.2)
        row['settled']=p.fields(s)
        st=row['settled']
        p.check(st['phase']==13 and st['menu_screen'] in (0,1) and not st['save_request'] and
                not st['save_result'] and not st['quit_after_save'] and not p.fresh_stats(s)['fault'],st)
        final=p.verify_final(path,before)
        row['final']=p.hashes(final)
        p.check(s.log().count('BOOT FeatherOS ARM926')==1,'发生二次启动')
    p.check(p.bg.banks(path)==final,'关机时发生写入')

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,required=True)
    out=parser.parse_args().out.resolve()
    p.check(__debug__ and p.ROOT==p.rb.BUILD_ROOT and p.current(p.ROOT),'请在正式构建根目录启用断言')
    build=p.artifacts(p.ROOT)
    p.layout.approve(build)
    p.check(not out.is_relative_to(p.ROOT),'请给出工程外新目录')
    out.mkdir(parents=True,exist_ok=False)
    report=dict(script=p.sha(Path(__file__).read_bytes()),helper=p.sha(Path(p.__file__).read_bytes()),
                layout=p.sha(Path(p.layout.__file__).read_bytes()),
                build=build,pcs=p.verify_elf(),seed={},cases={})
    with tempfile.TemporaryDirectory(prefix='ff-p-') as tmp:
        src=Path(tmp)/'seed.ram'
        p.seed(src,out/'seed',report['seed'])
        for i in range(3):
            for mode in ('running','watched'):
                name=f'{mode}-{i+1}'
                row=report['cases'][name]=dict(status='FAIL')
                try:
                    with tempfile.TemporaryDirectory(prefix='ff-p-') as td:
                        trial=Path(td)/'trial.ram'
                        shutil.copyfile(src,trial)
                        if mode=='running':uninterrupted(trial,out/name,row)
                        else:p.hotkeys(trial,out/name,row,'primary-copy',('f5','f9'))
                        p.check(p.hashes(p.bg.banks(src))==report['seed']['banks'],'基准盘已改变')
                        row['status']='PASS'
                except Exception:
                    row['error']=traceback.format_exc()
                    traceback.print_exc()
                p.dump(out/'summary.json',report)
                print(name,row['status'],flush=True)
    ok=all(v['status']=='PASS' for v in report['cases'].values())
    report['unchanged']=p.current(p.ROOT) and p.artifacts(p.ROOT)==build
    report['status']='PASS' if ok and report['unchanged'] else 'FAIL'
    p.dump(out/'summary.json',report)
    return int(report['status']!='PASS')

if __name__=='__main__':raise SystemExit(main())
