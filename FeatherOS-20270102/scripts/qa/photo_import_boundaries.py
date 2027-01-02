#!/usr/bin/env python3
"""在全新临时盘核验摄影存档的布局、字段、校验码与拒读行为。不会打开玩家盘。"""
import argparse, json, struct, tempfile, hashlib, sys, subprocess
from pathlib import Path

def word(buf,at,value):
    struct.pack_into('<I',buf,at,value)

def get(buf,at):
    return struct.unpack_from('<I',buf,at)[0]

def fnv(data):
    x=2166136261
    for c in data:x=((x^c)*16777619)&0xffffffff
    return x

def sha(data):
    return hashlib.sha256(data).hexdigest()

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--project',required=True,type=Path)
    parser.add_argument('--seed',required=True,type=Path)
    parser.add_argument('--out',required=True,type=Path)
    a=parser.parse_args()
    if not __debug__:parser.error('需要启用断言')
    project=a.project.resolve()
    sys.path.insert(0,str(project/'scripts'))
    from qemu_session import Session
    from upgrade_cases import title_load,import_slot
    from build_stamp import current,artifacts
    from device_audit import capture
    assert current(project)
    out=a.out.resolve()
    assert not out.is_relative_to(project)
    out.mkdir(parents=True,exist_ok=False)
    start=0x1000000
    stride=0x80000
    image=20
    ewram=image+112
    with a.seed.open('rb') as f:
        f.seek(start)
        raw=f.read(stride)
    assert len(raw)==stride and get(raw,12)==0xbfc79ff6
    assert get(raw,16)==fnv(raw[image:image+0x78470])
    assert get(raw,ewram+1452)==1 and get(raw,ewram+1488)>0
    checks=[
        ('old-journal',2,None,None),
        ('unknown-ROM',4,12,0x123abcde),
        ('unknown-version',4,4,123),
        ('old-interrupted',3,0,0),
        ('checksum',3,16,get(raw,16)^1),
        ('length',3,8,0x7846f),
        ('foreign-pointer',3,image+84,0x08000000),
        ('oversize-last-id',3,ewram+1452,40),
        ('points-21',3,ewram+1488,(get(raw,ewram+1488)&~31)|21),
        ('fourth-background',3,ewram+1492,get(raw,ewram+1492)|(3<<16)),
        ('invalid-filter',3,ewram+1504,get(raw,ewram+1504)|(7<<18)),
        ('bad-pin-weather-bits',3,ewram+1508,0x4001),
        ('invalid-first-context',3,ewram+1520,0x4001),
        ('pose-in-wrong-slot',3,ewram+1676+12,1),
        ('invalid-best',3,ewram+4*187,40),
        ('reserved-score-bits',3,ewram+1488,1<<25),
        ('integrated-header',2,12,0x96f2fb7b),
        ('game-next-header',2,12,0x5451f913),
        ('program-counter-ignored',2,image+60,0x01800000),
        ('invalid-footprint',4,image+88,0x100000),
    ]
    detail={'artifacts':artifacts(project),'qemu':subprocess.check_output(['qemu-system-arm','--version'],text=True).splitlines()[0],'cases':[]}
    for batch in range(0,len(checks),4):
        group=checks[batch:batch+4]
        with tempfile.TemporaryDirectory() as t:
            trial=Path(t)/'test.ram'
            with trial.open('xb') as f:
                f.truncate(128*1024*1024)
                f.seek(start)
                for label,expected,at,value in group:
                    record=bytearray(raw)
                    if at is not None:
                        word(record,at,value)
                        if at>=image:word(record,16,fnv(record[image:image+0x78470]))
                    f.write(record)
            def bank():
                with trial.open('rb') as f:
                    f.seek(start)
                    return sha(f.read(4*stride))
            before=bank()
            with Session(out/str(batch//4),trial) as s:
                title_load(s)
                actual=[s.state()[f'save_slots_{i}'] for i in range(4)]
                capture(s,'status')
                for row,code in zip(group,actual):
                    detail['cases'].append([row[0],row[1],code])
                (out/'result.json').write_text(json.dumps(detail,indent=2))
                assert actual==[x[1] for x in group],detail['cases'][-4:]
                if batch==0:
                    s.press('a')
                    s.until(lambda:s.state()['menu_screen']==9)
                    s.press('b')
                    s.until(lambda:s.state()['menu_screen']==2)
                    assert s.state()['last_id']==0
                elif batch==16:
                    import_slot(s,2)
                    assert s.state()['last_id']==1 and s.state()['last_points']==get(raw,ewram+1488)
                    s.tap_to_phase('tab',3)
                    assert not s.stats()['fault']
                else:
                    for i in range(4):
                        if i:s.press('down')
                        s.press('a')
                        assert s.state()['menu_screen']==2 and s.state()['last_id']==0
                assert 'FAULT code=' not in s.log()
            assert bank()==before
    detail['status']='PASS'
    (out/'result.json').write_text(json.dumps(detail,indent=2))
    print('PASS',len(detail['cases']),'cases, all four slots unchanged in each batch')
if __name__=='__main__':main()

