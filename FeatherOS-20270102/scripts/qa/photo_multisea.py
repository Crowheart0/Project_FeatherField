#!/usr/bin/python3
"""同一 v3 存档包含多个海上画面，逐张验证 3 个独立的图像缓存及各物种最佳图。"""
import argparse,json,shutil,sys,time,traceback,subprocess
from pathlib import Path
sys.dont_write_bytecode=True
import photo_save_roundtrip as base

def planes(s):
    s.state()
    f=s.runtime/'planes.bin'
    s.qmp('pmemsave',val=s.state_address+offset,size=base.SIDE*12,filename=str(f))
    b=f.read_bytes()
    assert len(b)==base.SIDE*12
    return [base.digest(b[i*base.SIDE:(i+1)*base.SIDE]) for i in range(12)]

def shoot(s):
    sail(s)
    before=0
    frames=[]
    for day in (1,2,3):
        s.until(lambda:s.state()['phase']==15 and s.state()['sea_day']==day)
        until=time.monotonic()+22
        while time.monotonic()<until:
            st=s.state()
            if st['phase']!=15 or st['sea_day']!=day or st['sea_clock']>=830:break
            if st['record_count']>before:
                frames.append([day,st['record_count'],st['last_id'],st['last_meta'],st['last_points'],st['last_scene']])
                before=st['record_count']
            if st['sea_count']>=5:break
            if any(st[f'flock_{i}_state']==0 and 88*16<=st[f'flock_{i}_x']<=152*16 for i in range(6)):
                s.key('a',80)
                time.sleep(.22)
            else:time.sleep(.05)
        st=s.state()
        if st['phase']==15 and st['sea_day']==day:
            assert st['sea_count']>0,('航段未摄得鸟',day)
            s.key('b',100)
    s.until(lambda:s.state()['phase']==2)
    base.save(s.folder/'observations.json',frames)
    st=s.state()
    assert st['record_count']>=3 and st['productive_legs']==3
    assert (st['first_meta']>>4&3)==0 and (st['last_meta']>>4&3)==2
    s.tap_to_phase('b',7)

def choose(s,idx):
    for _ in range(11):
        st=s.state()
        assert st['phase']==23 and not st['photo_detail'] and st['book_page']==0
        if st['album_cursor']==idx:break
        s.press('right')
    assert s.state()['album_cursor']==idx,idx
    s.press('ret')
    s.until(lambda:s.state()['photo_detail']==1)

def shot(s,mode,name):
    turn(s,mode)
    s.until(lambda:s.state()['photo_mode']==mode and not s.state()['render_busy'])
    time.sleep(.35)
    im=capture(s,name)
    assert im.size==(640,480)
    img=im.crop((37,116,437,346))
    assert len(img.getcolors(100000) or [])>4
    return base.digest(img.tobytes())

def unzoom(s):
    s.press('b')
    s.until(lambda:s.state()['phase']==23 and not s.state()['photo_detail'])

def compare(s,creating=False):
    assert s.state()['phase']==7
    album(s)
    st=s.state()
    ids=[i for i in range(30,39) if st[f'photo_{i}']]
    first,last=st['first_photo']-1,st['last_id']-1
    assert first in ids and last in ids and st['best_photo']-1 in ids
    raw=planes(s)
    blank=base.digest(bytes(base.SIDE))
    assert raw[9]!=raw[10] and blank not in raw[9:11]
    if creating:
        candidates=[i for i in ids if raw[i-30] not in (raw[9],raw[10],blank)]
        assert candidates,('没有与首张、最近均不同的第三张海鸟最佳照片',ids)
        pin=next((i for i in candidates if i not in (first,last)),candidates[0])
        choose(s,pin);s.press('a')
        s.until(lambda:s.state()['favorite']==pin+1 and not s.state()['render_busy'])
        unzoom(s)
    st=s.state()
    raw=planes(s)
    pin=st['favorite']-1
    assert pin in ids and raw[pin-30]==raw[11]
    assert len(set(raw[9:12]))==3 and blank not in raw[9:12],(first,pin,last,raw)
    for i in ids:
        assert st[f'behavior_{i}']==8 and st[f'print_{i}_3_meta']==st[f'photo_{i}']
        assert raw[i-30]!=blank
    for k in ('meta','points','scene'):
        assert st[f'pinned_{k}']==st[f'print_{pin}_3_{k}']
    fields={k:v for k,v in st.items() if k in ('atlas_seen','atlas_high','record_count','favorite',
        'best_photo','best_rating','first_photo','last_id','sea_gift','region_seen_12') or
        k.startswith(('origin_','first_context_','behavior_','print_','pinned_','last_','first_'))
        or k.startswith('photo_') and k[6:].isdigit()}
    pts={}
    for label in ['first','pinned','last']+[f'print_{i}_3' for i in ids]:
        v=fields[label+'_points']
        parts=[(v>>(5*j))&31 for j in range(5)]
        assert all(0<=x<=20 for x in parts) and 0<sum(parts)<=100
        pts[label]=parts
    views={}
    for i in ids:
        choose(s,i)
        best=shot(s,0,'best-'+str(i))
        action=shot(s,4,'wings-'+str(i))
        assert best==action,(i,best,action)
        views['best-'+str(i)]=best
        if i==last:views['last']=shot(s,5,'last')
        if i==pin:
            views['pin']=shot(s,6,'pin')
            assert views['pin']==best
        if i==first:views['first']=shot(s,7,'first')
        unzoom(s)
    assert len({views[k] for k in ('first','last','pin')})==3
    assert planes(s)==raw
    data=dict(first=first,last=last,pin=pin,ids=ids,fields=fields,views=views,sea_planes=raw,scores=pts)
    base.save(s.folder/'album.json',data)
    base.healthy(s)
    s.tap_to_phase('b',3)
    s.tap_to_phase('tab',7)
    return data

def run(a):
    out=a.out.resolve()
    disk=out/'case.ram'
    if a.action=='seed':
        with Session(out/'shoot',disk) as s:
            shoot(s)
            want=compare(s,True)
            menu(s,1)
            assert s.state()['menu_row']==0 and base.status(s)==[0,0,0,0]
            s.press('a');done(s)
        assert base.header(disk,0)[3]=='0xbfc79ff6'
        slot=0
    else:
        src=a.source.resolve()
        seed=src/'case.ram'
        reference=json.loads((src/'case.json').read_text())
        assert reference['status']=='PASS' and reference['action']=='seed'
        assert base.header(seed,0)[3]=='0xbfc79ff6'
        want=json.loads((src/'expected.json').read_text())
        old=base.hashes(seed)
        assert old==reference['slots']
        shutil.copyfile(seed,disk)
        with Session(out/'import',disk) as s:
            title_load(s)
            assert base.status(s)==[2,0,0,0]
            import_slot(s,0)
            base.equal(want,compare(s))
            assert old==base.hashes(disk)
            menu(s,1)
            assert base.status(s)==[2,0,0,0] and s.state()['menu_row']==0
            s.press('down');assert s.state()['menu_row']==1
            s.press('a');done(s)
        now=base.hashes(disk)
        assert base.hashes(seed)==old and all(now[k]==old[k] for k in ('0','2','3','v2'))
        assert now['1']!=old['1'] and base.header(disk,1)[3]!='0xbfc79ff6'
        slot=1
    base.save(out/'expected.json',want)
    saved=base.hashes(disk)
    with Session(out/'cold',disk) as s:
        title_load(s)
        flags=base.status(s)
        assert flags[slot]>>31 and flags[2:]==[0,0]
        if slot:assert flags[0]==2
        if slot:s.press('down')
        assert s.state()['menu_row']==slot
        s.press('a');done(s);s.tap_to_phase('a',7)
        base.equal(want,compare(s))
    assert saved==base.hashes(disk)
    return {'slots':saved,'flags':flags,'first':want['first'],'last':want['last'],'pinned':want['pin'],
        'species':want['ids'],'shots':want['fields']['record_count'],'views':want['views'],
        'header':base.header(disk,slot)}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('action',choices=('seed','import'))
    p.add_argument('--project',type=Path,default=Path.cwd())
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--source',type=Path)
    a=p.parse_args()
    if not __debug__:p.error('必须启用断言')
    if bool(a.source)!=(a.action=='import'):p.error('导入需要 --source，生成不可传 --source')
    root=a.project.resolve()
    out=a.out.resolve()
    assert not out.is_relative_to(root)
    if a.source:assert not out.is_relative_to(a.source.resolve())
    sys.path.insert(0,str(root/'scripts'))
    global Session,menu,done,album,turn,title_load,import_slot,sail,capture,offset
    from run import ROOT
    from build_stamp import current,artifacts
    from qemu_session import Session
    from upgrade_cases import title_load,import_slot
    from fieldbook_cases import menu,done
    from qa.device import sail
    from qa.camera import album,turn
    from device_audit import capture
    assert current(root) and root==ROOT
    offset=base.sea_address(root)
    build=artifacts(root)
    assert (build['feather.gba']==base.OLD)==(a.action=='seed')
    out.mkdir(parents=True,exist_ok=False)
    evidence=dict(action=a.action,build=build,project=str(root),offset=hex(offset),
                  script=base.digest(Path(__file__).read_bytes()),dependency=base.digest(Path(base.__file__).read_bytes()),
                  qemu=subprocess.check_output(['qemu-system-arm','--version'],text=True).splitlines()[0])
    try:
        evidence.update(run(a))
        assert current(root) and artifacts(root)==build
        evidence['status']='PASS'
    except Exception:
        evidence.update(status='FAIL',trace=traceback.format_exc())
        print(evidence['trace'],flush=True)
    base.save(out/'case.json',evidence)
    print(a.action,evidence['status'],evidence.get('species'),evidence.get('shots'),out)
    return int(evidence['status']!='PASS')

if __name__=='__main__':raise SystemExit(main())

