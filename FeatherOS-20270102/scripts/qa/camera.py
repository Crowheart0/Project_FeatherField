"""Self-contained photographic tests. All save files live in temporary directories."""
import argparse,sys,json,re,shutil,tempfile,traceback,subprocess,hashlib,time
from pathlib import Path
from device_audit import ready,capture
from qemu_session import Session
from run import ROOT
from build_stamp import current
from qa.runner import write, single_dir, input_stamp, HERE
from qa.device import sail,menu,done,title_load,import_slot
from repair_cases import album_disk,V3
REPORT=ROOT/'tests/photography'
OUTPUT=ROOT/'build/qa'
CAT=[
 ('枚举合法时段、站点、停栖和飞行姿态，并逐一验证提示','39 种共 74 格，12 种只有 1 格，欧亚鸲 4 格，海鸟仅飞行'),
 ('分别改变对焦、构图、时机、行为、追踪，覆盖星级分界','五项均可独立失分，每项至多 20，最高 100，临界星级正确'),
 ('四种行为分别记录，同分、低分和高分重拍，再将整机写盘读回','不重复授章，同分保留先拍，最佳更新，首次与置顶保持原图'),
 ('甲板固定等待、反向、末刻平移、顺向追踪、换鸟、离框','分数能区分追踪质量，换鸟清零，空按不记录'),
 ('失焦、取消、空相册逐种左右切换行为和尝试置顶','未拍不评分，跳过不可达姿态，能正常返回'),
 ('真实键盘拍摄欧亚鸲，查看详情、首张和置顶，保存后重启','评分分项合法，首张、置顶与相册一致，重启后分数及像素一致'),
 ('真实飞行抓拍，查看行为页，切换全部物种与缺失线索','拍到飞行，实际朝向入册，未拍的动作只有提示，能退出'),
 ('甲板实拍后结束航程，从图鉴进入评分，固定照片后再查看','海鸟仅有展翼，评分合法，固定后画面一致'),
 ('用升级前卡带标识构造旧相册并通过主菜单导入','保留原照片和行为，不虚构原始像素或分数'),
 ('逐像素对照实际取景与回放，覆盖滤镜、镜像、天气、海面、展览','可见区除瞄准器外的画面一致，重复与切换物种无残留'),
]
def album(s):
    s.tap_to_phase('tab',3);s.tap_to_phase('up',23)
def stamp(i):
    files=[HERE/'camera.py',HERE/'device.py',HERE/'disk.py']
    if i<=5:files.extend([HERE/'guest.py',HERE/'guest.c',HERE/'camera_checks.h'])
    if i==10:files.append(HERE/'compare.c')
    return input_stamp(files)
def frame(s,name):
    s.until(lambda:not s.state()['render_busy'])
    time.sleep(.3)
    im=capture(s,name)
    # capture() already saved the image in this session's evidence directory.
    # Only the full suite may publish to the shared gallery.
    if OUTPUT in s.folder.parents:
        shutil.copyfile(s.folder/(name+'.png'),REPORT/(name+'.png'))
    return im
def photo(s,name):
    im=frame(s,name)
    # The LCD occupies x20..619 and y36..435 on the 640 x 480 host.
    cut=im.crop((43,120,432,340))
    return hashlib.sha256(cut.tobytes()).hexdigest()
def points(st):
    p=st['last_points'];parts=[(p>>(i*5))&31 for i in range(5)]
    assert all(v<=20 for v in parts) and 0<sum(parts)<=100
    return parts
def turn(s,n):
    for _ in range(9):
        if s.state()['photo_mode']==n:return
        s.press('right')
    raise AssertionError(('photo not reachable',n))
def cam6(out):
    with tempfile.TemporaryDirectory() as d:
        p=Path(d)/'robin.ram'
        with Session(out/'land',p) as s:
            ready(s);s.start_field();s.start_watch(wanted=4);time.sleep(.22);s.lock_focus()
            s.until(lambda:s.state()['phase']==1)
            st=s.state();parts=points(st)
            assert st['last_id']==1 and st['behavior_0']==2 and st['print_0_1_points']==st['last_points']
            album(s);frame(s,'album');s.press('ret');assert s.state()['photo_detail']
            a=photo(s,'review');s.press('a');turn(s,6)
            assert s.state()['pinned_points']==st['last_points']
            assert photo(s,'pin')==a
            turn(s,7);assert photo(s,'first')==a
            s.press('b');s.tap_to_phase('b',3);s.tap_to_phase('tab',1)
            menu(s,1);s.press('a');done(s)
        with Session(out/'reopen',p) as s:
            title_load(s);s.press('a');done(s);s.tap_to_phase('a',1)
            album(s);s.press('ret');turn(s,6)
            assert s.state()['pinned_points']==st['last_points'] and photo(s,'reopen')==a
            assert not s.stats()['fault']
        return dict(components=parts,total=sum(parts),frame=a)
def cam7(out):
    with Session(out) as s:
        ready(s);s.start_field();s.observe(flying=True);st=s.state()
        assert st['last_scene']&(1<<25) and st['behavior_0']==8
        album(s);s.press('ret');turn(s,4)
        a=photo(s,'flight');turn(s,1);assert a!=photo(s,'hint')
        s.press('b');s.press('tab');s.press('left')
        assert s.state()['album_cursor']==38
        frame(s,'seabird-checklist');s.press('ret');s.press('right')
        assert s.state()['photo_mode']==4
        s.press('left');s.press('tab')
        assert s.state()['album_cursor']==0 and s.state()['photo_mode']==5
        s.press('b');s.tap_to_phase('b',3)
        return dict(components=points(st),scene=st['last_scene'],frame=a)
def cam8(out):
    with Session(out) as s:
        sail(s)
        for _ in range(80):
            if s.state()['record_count']:break
            now=s.state()
            if any(now[f'flock_{j}_state']==0 and 95*16<=now[f'flock_{j}_x']<=145*16 for j in range(6)):s.key('a',70)
            time.sleep(.09)
        st=s.state();assert st['last_id']>=31 and st['record_count']==1
        frame(s,'sea-mark')
        for _ in range(3):s.press('b')
        s.until(lambda:s.state()['phase']==2)
        s.tap_to_phase('b',7);album(s);s.press('ret')
        a=photo(s,'sea-print');s.press('right')
        assert s.state()['photo_mode']==4
        s.press('a');turn(s,6)
        assert photo(s,'sea-pinned')==a
        return dict(components=points(st),scene=st['last_scene'],frame=a)
def cam9(out):
    with tempfile.TemporaryDirectory() as d:
        import struct
        p=Path(d)/'previous.ram';album_disk(p)
        with p.open('r+b') as f:f.seek(V3+12);f.write(struct.pack('<I',0x78cc0609))
        with Session(out,p) as s:
            title_load(s);import_slot(s,0);album(s);s.press('ret')
            st=s.state()
            assert st['photo_0']==15 and st['behavior_0']==8 and not st['print_0_3_points']
            frame(s,'archive');return dict(photo=st['photo_0'],behavior=8,score=None)
def execute(i,out):
    if i<=5:
        from qa.guest import session
        serial=session();(out/'serial.log').write_text(serial)
        line=next(x for x in serial.splitlines() if x.startswith(f'EXTRA CAM-{i:02} '))
        assert ' PASS ' in line,line
        return dict(result=line)
    if i==10:
        with tempfile.TemporaryDirectory() as tmp:
            exe=Path(tmp)/'compare'
            subprocess.run(['gcc','-std=c99','-O2','-Ibuild/game_assets','scripts/qa/compare.c','src/game/rules.c','-o',exe],cwd=ROOT,check=True)
            p=subprocess.run([exe],text=True,capture_output=True,check=False)
            assert p.returncode==0,p.stderr
            return dict(result=p.stdout.strip())
    return globals()['cam'+str(i)](out)
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--photos',action='store_true')
    parser.add_argument('--case',choices=[f'CAM-{i:02}' for i in range(1,len(CAT)+1)])
    parser.add_argument('--list',action='store_true')
    args=parser.parse_args()
    if not __debug__:parser.error('assertions required')
    if args.list:print('\n'.join(f'CAM-{i:02} {v[0]}' for i,v in enumerate(CAT,1)));return 0
    if not current(ROOT):subprocess.run([sys.executable,'scripts/build.py'],check=True,cwd=ROOT)
    report=single_dir(args.case) if args.case else REPORT
    report.mkdir(parents=True,exist_ok=True)
    rows=[]
    for i,(purpose,expected) in enumerate(CAT,1):
        cid=f'CAM-{i:02}'
        if args.case and args.case!=cid:continue
        out=report/'evidence' if args.case else OUTPUT/cid
        out.mkdir(exist_ok=True,parents=True)
        initial=stamp(i)
        row=dict(id=cid,purpose=purpose,expected=expected,command='python3 scripts/test.py --case '+cid,
                 environment='QEMU ARM / FeatherOS' if i<10 else 'native pixel comparator',
                 build=initial['build'],stamp=initial)
        try:
            row['actual']=execute(i,out)
            assert stamp(i)==initial and current(ROOT)
            row['status']='PASS'
        except Exception as exc:
            row.update(status='FAIL',actual={'error':str(exc)[-500:]})
            traceback.print_exc()
        print(cid,row['status'],str(row['actual'])[:140],flush=True)
        write(report/(cid+'.json'),row);rows.append(row)
    if not args.case:
        write(REPORT/'results.json',rows)
        lines=['# 摄影专项实测','','CAM-01 至 09 在自制内核里运行，CAM-10 使用相同的像素绘制代码执行原生逐像素比对。','',
               '|编号|测试目的和操作|预期|实测|单独运行|','|---|---|---|---|---|']
        for r in rows:
            lines.append('| '+' | '.join([r['id'],r['purpose'],r['expected'],r['status']+' '+str(r['actual']).replace('|','/'),'\x60'+r['command']+'\x60'])+' |')
        (REPORT/'results.md').write_text('\n'.join(lines)+'\n',encoding='utf8')
    return int(any(r['status']!='PASS' for r in rows))
