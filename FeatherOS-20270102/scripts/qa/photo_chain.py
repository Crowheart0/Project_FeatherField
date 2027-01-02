#!/usr/bin/python3
"""CAM-09 的无分数旧相册，经迁移版另存后再导入新卡带，最后完全冷启动。"""
from pathlib import Path
import argparse, sys, struct, subprocess, tempfile, shutil, json, hashlib, time

def worker(root,folder,ram,phase):
    sys.path.insert(0,str(root/'scripts'))
    from run import ROOT
    from build_stamp import current,artifacts
    from qemu_session import Session
    from repair_cases import album_disk,V3,STRIDE
    from upgrade_cases import title_load,import_slot
    from fieldbook_cases import menu,done
    from qa.camera import album
    from device_audit import capture
    assert ROOT==root and current(root)
    hashes=artifacts(root)
    assert (hashes['feather.gba']=='daacdcc1ee93cb49a1fee6c4de38a64f5f0da4bbefdff8e14ed8179a4e5cb90e')==(phase==0)
    if phase==0:
        temp=ram.parent/'fixture.ram'
        album_disk(temp)
        with temp.open('rb') as src,ram.open('xb') as dst:
            src.seek(V3)
            block=bytearray(src.read(STRIDE))
            struct.pack_into('<I',block,12,0x78cc0609)
            dst.truncate(128*1024*1024)
            dst.seek(V3);dst.write(block)
    def banks():
        with ram.open('rb') as f:
            f.seek(0xe00000)
            old=hashlib.sha256(f.read(0x1c0000)).hexdigest()
            f.seek(V3)
            return [hashlib.sha256(f.read(STRIDE)).hexdigest() for _ in range(4)]+[old]
    def status(s):
        st=s.state()
        return [st['save_slots_'+str(i)] for i in range(4)]
    before=banks()
    with Session(folder/'qemu',ram) as s:
        title_load(s)
        flags=status(s)
        assert flags[:phase+1]==[2]*(phase+1) if phase<2 else flags[:2]==[2,2]
        assert flags[phase+1:]==[0]*(3-phase)
        if phase<2:
            import_slot(s,phase)
        else:
            assert flags[2]>>31
            s.press('down');s.press('down')
            assert s.state()['menu_row']==2
            s.press('a');done(s);s.tap_to_phase('a',7)
        album(s);s.press('ret')
        s.until(lambda:not s.state()['render_busy'])
        time.sleep(.35)
        st=s.state()
        keys=['photo_0','behavior_0','print_0_3_points','favorite','first_photo','pinned_meta',
              'pinned_points','first_points','last_id','first_context_0','record_count']
        fields={k:st[k] for k in keys}
        assert st['photo_0']==15 and st['behavior_0']==8 and st['favorite']==1 and st['first_photo']==1,fields
        assert st['pinned_meta']==15 and not any(st[k] for k in keys[6:10]+['print_0_3_points']),fields
        screen=capture(s,'archive')
        pixel=hashlib.sha256(screen.crop((37,116,437,346)).tobytes()).hexdigest()
        assert before==banks()
        if phase<2:
            s.press('b');s.tap_to_phase('b',3);s.tap_to_phase('tab',7)
            menu(s,1)
            assert not status(s)[phase+1]
            for _ in range(phase+1):s.press('down')
            assert s.state()['menu_row']==phase+1
            s.press('a');done(s)
        assert s.stats()['fault']==0 and 'FAULT code=' not in s.log()
    after=banks()
    assert [i for i in range(5) if after[i]!=before[i]]==([phase+1] if phase<2 else [])
    assert current(root) and artifacts(root)==hashes
    result=dict(fields=fields,photo=pixel,slots=flags,before=before,after=after,artifacts=hashes)
    (folder/'state.json').write_text(json.dumps(result,indent=2)+'\n')

if __name__=='__main__':
    if not __debug__:raise SystemExit('请启用断言')
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--old',type=Path,required=True)
    p.add_argument('--project',type=Path,default=Path.cwd())
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--step',type=int,choices=(0,1,2),help=argparse.SUPPRESS)
    a=p.parse_args()
    old,root,out=map(Path.resolve,(a.old,a.project,a.out))
    assert old!=root and not any(out.is_relative_to(x) for x in [old,root])
    out.mkdir(parents=True,exist_ok=False)
    if a.step is not None:
        worker(old if a.step==0 else root,out,out.parent/'private'/'trial.ram',a.step)
    else:
        with tempfile.TemporaryDirectory(dir=out) as t:
            tmp=Path(t);(tmp/'private').mkdir()
            stages=[]
            for i in range(3):
                dest=tmp/str(i)
                try:
                    subprocess.run([sys.executable,'-B',Path(__file__).resolve(),'--old',old,'--project',root,
                                    '--out',dest,'--step',str(i)],check=True)
                    stages.append(json.loads((dest/'state.json').read_text()))
                finally:
                    if dest.is_dir():shutil.copytree(dest,out/str(i))
            assert all(r['fields']==stages[0]['fields'] and r['photo']==stages[0]['photo'] for r in stages)
            assert all(a['after']==b['before'] for a,b in zip(stages,stages[1:]))
            (out/'result.json').write_text(json.dumps(dict(status='PASS',stages=stages),indent=2)+'\n')
            print('PASS',stages[-1]['fields'])
