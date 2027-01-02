#!/usr/bin/python3
"""真实 QEMU 摄影存档跨版复现。输出必须是全新目录，任何步骤均不打开玩家磁盘。"""
import argparse, collections, hashlib, json, re, shutil, struct, subprocess, sys, time, traceback
from pathlib import Path

sys.dont_write_bytecode=True
VERSIONS={
    'course': (hex(0x03e46b40),'db4570b8bf589cf9702086cbbb731566bd80c8cb7e63dc5c76a9e00b9f7989a9'),
    'stability': ('0xf3e3fcac','7147ba351ca55aa35762836a712db764dc82958579cbeee585823173419feca9'),
    'stories': ('0x135fe0e8','b32dfbc6fda7782463853b744caa2088df1b01f5ef15f8799cfc4402dd2ec5f3'),
    'release': ('0x14b6674c','755d8239f513a8ae52bdeda753385b9744536492c48d64a821ea749c8c79518b'),
    'baseline': ('0xbfc79ff6','daacdcc1ee93cb49a1fee6c4de38a64f5f0da4bbefdff8e14ed8179a4e5cb90e'),
    'integrated': ('0x96f2fb7b','9f7d66c3a8a231d64a897bdb7a8e31693a2056ff065845740b38b3fb33da21da'),
    'game-next': ('0x5451f913','592f06cef11025885c6b2289546b46b258ebe1b31c1ee24b7989bbeb2d82c778'),
}
OLD_FINGERPRINT,OLD=VERSIONS['baseline']
BASE, STRIDE = 0x1000000, 0x80000
SIDE = 48*48*2

def digest(data):
    return hashlib.sha256(data).hexdigest()

def save(path,x):
    path.write_text(json.dumps(x,indent=2,ensure_ascii=False)+'\n',encoding='utf8')

def read_segment(disk,offset,size):
    with disk.open('rb') as f:
        f.seek(offset)
        data=f.read(size)
    assert len(data)==size
    return data

def hashes(disk):
    assert disk.stat().st_size==128*1024*1024
    return {str(i):digest(read_segment(disk,BASE+STRIDE*i,STRIDE)) for i in range(4)} | {
        'v2':digest(read_segment(disk,0xe00000,0x1c0000))}

def header(disk,i):
    a=struct.unpack('<5I',read_segment(disk,BASE+i*STRIDE,20))
    assert a[:3]==(0x53415645,3,0x78470),a
    return [hex(x) for x in a]

def sea_address(root):
    raw=subprocess.check_output(['arm-none-eabi-nm','-S',str(root/'build/game.elf')],text=True)
    m=re.search(r'^([0-9a-fA-F]+)\s+([0-9a-fA-F]+)\s+\w\s+sea_prints(?:\.\d+)?$',raw,re.M)
    assert m,'无法从 game.elf 定位 sea_prints'
    offset,n=int(m[1],16)-0x02000000,int(m[2],16)
    assert 0<=offset and offset+n<=0x40000 and n==SIDE*12,(offset,n)
    return offset

def sea_planes(s,species):
    dump=s.runtime/'sea-planes.bin'
    s.qmp('pmemsave',val=s.state_address+SEA_OFFSET,size=SIDE*12,filename=str(dump))
    buf=dump.read_bytes()
    assert len(buf)==12*SIDE
    planes=[digest(buf[i*SIDE:(i+1)*SIDE]) for i in range(12)]
    if species>=30:
        assert planes[species-30]==planes[9]==planes[10]==planes[11]!=digest(bytes(SIDE)),planes
    return planes

def status(s):
    st=s.state()
    return [st['save_slots_'+str(i)] for i in range(4)]

def healthy(s):
    assert 'SELFTEST failures=0' in s.log() and 'FAULT code=' not in s.log()
    assert s.stats().get('fault')==0,s.stats()

def archive_view(s,name,mode):
    turn(s,mode)
    s.until(lambda:s.state()['photo_mode']==mode and not s.state()['render_busy'])
    time.sleep(.35)
    img=capture(s,name)
    assert img.size==(640,480),img.size
    # draw_print(7,32,2) 得到 160×92 的原图，按 PL110 2.5 倍映射取完整图面。
    frame=img.crop((37,116,437,346))
    assert len(frame.getcolors(100000) or [])>4,name
    return digest(frame.tobytes())

def review(s,kind,pin=False):
    start=s.state()['phase']
    assert start in (1,7),start
    album(s)
    s.press('ret')
    st=s.state()
    idx=st['album_cursor']
    assert st['photo_detail'] and st['photo_mode']==0 and st['record_count']==1
    assert 0<=idx<39 and idx+1==st['last_id']==st['first_photo']==st['best_photo']
    pose=(st['last_meta']>>2)&3
    assert (idx==0 and pose==1) if kind=='land' else (idx>=30 and pose==3)
    assert st['behavior_'+str(idx)]==1<<pose
    assert st['photo_'+str(idx)]==st['first_context_'+str(idx)]==st['last_meta']
    if pin:
        assert not st['favorite']
        s.press('a')
        s.until(lambda:s.state()['favorite']==idx+1)
    st=s.state()
    assert st['favorite']==idx+1
    for k in ('meta','points','scene'):
        assert st[f'print_{idx}_{pose}_{k}']==st['last_'+k]==st['first_'+k]==st['pinned_'+k]
    parts=[(st['last_points']>>(5*i))&31 for i in range(5)]
    assert all(0<=i<=20 for i in parts) and 0<sum(parts)<=100
    views={label:archive_view(s,label,mode) for label,mode in (
        ('best',0),('action',pose+1),('latest',5),('pinned',6),('first',7))}
    assert len(set(views.values()))==1,views
    # 保留所有 39 种及每种四个行为，空格也逐字核对，防止导入时污染相邻项。
    fields={k:v for k,v in st.items() if k in (
        'record_count','favorite','first_photo','last_id','best_photo','best_rating',
        'atlas_seen','atlas_high') or k.startswith(('origin_','first_context_','behavior_',
        'print_','pinned_','last_','first_')) or re.fullmatch(r'photo_\d+',k)}
    assert sum(k.startswith('print_') for k in fields)==39*4*3
    result=dict(species=idx,behavior=pose,parts=parts,total=sum(parts),fields=fields,
                views=views,sea_planes=sea_planes(s,idx))
    save(s.folder/'album.json',result)
    healthy(s)
    s.press('b')
    s.tap_to_phase('b',3)
    s.tap_to_phase('tab',start)
    return result

def equal(a,b):
    if a!=b:
        diffs=[(k,a.get(k),b.get(k)) for k in a.keys()|b.keys() if a.get(k)!=b.get(k) and k!='fields']
        diffs+= [(k,a['fields'].get(k),b['fields'].get(k)) for k in a['fields'].keys()|b['fields'].keys()
                 if a['fields'].get(k)!=b['fields'].get(k)]
        raise AssertionError(diffs[:24])

def save_empty(s,i):
    menu(s,1)
    assert s.state()['menu_row']==0 and status(s)[i]==0
    for _ in range(i):s.press('down')
    assert s.state()['menu_row']==i
    s.press('a')
    done(s)
    healthy(s)

def reload_at(folder,disk,kind,slot,phase,expected):
    before=hashes(disk)
    with Session(folder,disk) as s:
        title_load(s)
        slots=status(s)
        assert slots[slot]>>31 and slots[2:]==[0,0],slots
        if slot:assert slots[0]==2,slots
        capture(s,'slots')
        for _ in range(slot):s.press('down')
        assert s.state()['menu_row']==slot
        s.press('a')
        done(s)
        s.tap_to_phase('a',phase)
        equal(expected,review(s,kind))
    assert before==hashes(disk),'只读冷启动后槽发生变化'
    return slots

def seed(folder,kind):
    disk=folder/'original.ram'
    assert not disk.exists()
    with Session(folder/'shoot',disk) as s:
        if kind=='land':
            ready(s)
            s.start_field()
            s.start_watch(wanted=4)
            time.sleep(.22)
            s.lock_focus()
            s.until(lambda:s.state()['phase']==1)
        else:
            # 与 CAM-08 相同，使用键盘选择内建测试模式航行，无内存注入。
            sail(s)
            for _ in range(90):
                st=s.state()
                if st['record_count']:break
                if any(st[f'flock_{i}_state']==0 and 95*16<=st[f'flock_{i}_x']<=145*16 for i in range(6)):
                    s.key('a',70)
                    s.until(lambda:not s.state()['render_busy'])
                time.sleep(.12)
            assert s.state()['record_count']==1
            capture(s,'mark')
            for _ in range(3):s.press('b')
            s.until(lambda:s.state()['phase']==2)
            s.tap_to_phase('b',7)
        expected=review(s,kind,True)
        save_empty(s,0)
    h=header(disk,0)
    assert h[3]==OLD_FINGERPRINT,h
    old=hashes(disk)
    save(folder/'expected.json',expected)
    slots=reload_at(folder/'cold',disk,kind,0,1 if kind=='land' else 7,expected)
    return dict(old_slots=old,old_header=h,slots=slots)

def migrate(folder,kind,source):
    prev=source/kind
    info=json.loads((prev/'case.json').read_text())
    assert info['status']=='PASS' and info['build']['feather.gba']==OLD and info['action']=='seed'
    expected=json.loads((prev/'expected.json').read_text())
    if OLD==VERSIONS['course'][1]:
        assert info['sea_offset']=='0x17f64' and info['kind']==kind
        if kind=='sea':
            assert expected['fields']['last_scene']>>13, '课程终验版原始实拍海照缺少曝光编号'
    original=prev/'original.ram'
    before=hashes(original)
    assert before==info['old_slots'] and header(original,0)[3]==OLD_FINGERPRINT
    disk=folder/'copy.ram'
    assert not disk.exists()
    shutil.copyfile(original,disk)
    with Session(folder/'import',disk) as s:
        title_load(s)
        visible=status(s)
        capture(s,'old-slots')
        assert visible==[2,0,0,0],visible
        import_slot(s,0)
        equal(expected,review(s,kind))
        assert hashes(disk)==before,'仅导入就改写了磁盘'
        save_empty(s,1)
    after=hashes(disk)
    assert before['1']!=after['1']
    assert all(before[k]==after[k] for k in ('0','2','3','v2'))
    newh=header(disk,1)
    assert newh[3]!=OLD_FINGERPRINT
    slots=reload_at(folder/'restart',disk,kind,1,7,expected)
    assert hashes(original)==before
    return dict(old_slots=before,after_slots=after,slots=slots,import_flags=visible,new_header=newh)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('action',choices=('seed','import'))
    p.add_argument('--project',type=Path,default=Path.cwd())
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--source',type=Path)
    p.add_argument('--case',choices=('land','sea','both'),default='both')
    p.add_argument('--old-version',choices=tuple(VERSIONS),default='baseline')
    a=p.parse_args()
    global OLD_FINGERPRINT, OLD
    OLD_FINGERPRINT,OLD=VERSIONS[a.old_version]
    if not __debug__:p.error('必须开启 Python 断言')
    if (a.action=='import') != bool(a.source):p.error('只有导入操作需要 --source')
    root=a.project.resolve();out=a.out.resolve()
    if out.is_relative_to(root):p.error('输出应在工程目录外')
    if a.source and out.is_relative_to(a.source.resolve()):p.error('不能在种子目录内写结果')
    sys.path.insert(0,str(root/'scripts'))
    global Session,ready,capture,menu,done,title_load,import_slot,sail,turn,album,SEA_OFFSET
    from qemu_session import Session
    from run import ROOT
    from build_stamp import current,artifacts
    from device_audit import ready,capture
    from fieldbook_cases import menu,done
    from upgrade_cases import title_load,import_slot
    from qa.device import sail
    from qa.camera import turn,album
    assert ROOT==root and current(root)
    build=artifacts(root)
    assert (build['feather.gba']==OLD)==(a.action=='seed'),build
    SEA_OFFSET=sea_address(root)
    out.mkdir(parents=True,exist_ok=False)
    qemu=subprocess.check_output(['qemu-system-arm','--version'],text=True).splitlines()[0]
    statuses={}
    for k in ('land','sea') if a.case=='both' else [a.case]:
        folder=out/k;folder.mkdir()
        entry=dict(action=a.action,kind=k,project=str(root),build=build,qemu=qemu,sea_offset=hex(SEA_OFFSET),
                   script=digest(Path(__file__).read_bytes()))
        try:
            result=seed(folder,k) if a.action=='seed' else migrate(folder,k,a.source.resolve())
            entry.update(result)
            assert current(root) and artifacts(root)==build
            entry['status']='PASS'
        except Exception:
            entry.update(status='FAIL',trace=traceback.format_exc())
            print(entry['trace'],flush=True)
        save(folder/'case.json',entry)
        statuses[k]=entry['status']
        print(k,entry['status'],folder,flush=True)
    save(out/'summary.json',statuses)
    return int(set(statuses.values())!={'PASS'})

if __name__=='__main__':raise SystemExit(main())

