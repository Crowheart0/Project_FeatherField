#!/usr/bin/python3
"""离线核对历史构建的 A/B 重放。原始失败仍记为 FAIL。"""
from pathlib import Path
import argparse
import difflib
import hashlib
import json
import re
import sys

HERE=Path(__file__).resolve().parent
ELF='e09e03707fa5af4ae3179d28f46d24bcab80f28e58dba071510d6348c7d7b70c'
ROM='db4570b8bf589cf9702086cbbb731566bd80c8cb7e63dc5c76a9e00b9f7989a9'
SOURCE={'old':'8cf66ae6f66f96079790f084da3139111b2fb32044e5a2d4e7b1846266952f3b',
        'fixed':'bf58be4d0f9a7164fd19bfd2a638c60f9a573e26e366fa543759a2983b866858'}
TARGETS=('T05-backup-mid-f5-f9','T05-primary-mid-f9-f5','T05-primary-mid-f5-f9')
STAGES=('start','backup-mid','primary-mid','precommit','published')
NAMES=['T02','T05-cut-precommit','T05-cut-published']+[
    f'T05-{stage}-{order}' for stage in STAGES for order in ('f5-f9','f9-f5')]
SAVE='EVENT SNAPSHOT SAVED'
LOAD='EVENT SNAPSHOT RESTORED'

def check_source():
    assert __debug__
    for label,want in SOURCE.items():
        assert hashlib.sha256((HERE/label/'run2.py').read_bytes()).hexdigest()==want
    a=(HERE/'old/run2.py').read_text().splitlines(True)
    b=(HERE/'fixed/run2.py').read_text().splitlines(True)
    diff=''.join(difflib.unified_diff(a,b,fromfile='a/run2.py',tofile='b/run2.py'))
    assert diff==(HERE/'stop-reply.patch').read_text()
    assert ''.join(a).split('def stop_enter(')[0]==''.join(b).split('def stop_enter(')[0]
    assert ''.join(a).split('def inspect(')[1]==''.join(b).split('def inspect(')[1]

def load(p):
    return json.loads(p.read_text(encoding='utf-8'))

def read_case(dest,name,mode,r,seed):
    case=dest/name/'keys'
    raw=(case/'serial.log').read_text()
    trace=(case/'diagnostic.log').read_text() if (case/'diagnostic.log').exists() else ''
    events=load(case/'events.json')
    replies=[x['gdb_reply'] for x in events if 'gdb_reply' in x]
    addr='13c0000' if 'backup-mid' in name else '11c0000'
    assert r['entry']['watch']=='0x'+addr
    assert r['entry']['pc'] in ('0x12870','0x12874')
    order=name.split('-')[-2:]
    assert r['keys']==order
    boots=raw.count('BOOT FeatherOS ARM926')
    faults=[list(pair) for pair in re.findall(r'DFSR (0x[0-9a-fA-F]+) DFAR (0x[0-9a-fA-F]+)',trace)]
    seq=[line for line in raw.splitlines() if line.startswith(('BOOT ','EVENT ','FAULT '))]
    ps2=bytes(int(line.split()[1],16) for line in (case/'ps2.log').read_text().splitlines() if line.startswith('PS2 '))
    keys=[3,1] if order[0]=='f5' else [1,3]
    assert bytes(keys) in ps2
    if mode=='old':assert not replies
    else:
        assert len(replies)==1 and replies[0].startswith('T05') and f'watch:{addr};' in replies[0]
    if r['status']=='PASS':
        assert boots==1 and not faults and raw.count('SELFTEST failures=0\n')==1
        assert r['ps2_guard']==r['ps2_retired']==keys
        assert r['guard']['pc']==('0x13810' if 'backup-mid' in name else '0x138c8')
        assert r['clean']['pc']=='0x1469c' and r['clean']['magic']=='0x53415645' and r['clean']['undo']=='0x0'
        assert all(r[k]['events']==[SAVE] for k in ('entry','guard','clean'))
        assert r['events']==[s for s in seq if s.startswith('EVENT ')]==[SAVE]+([SAVE,LOAD] if keys[0]==3 else [LOAD,SAVE])
        assert r['list']==[0x80610001]*3+[0x80010000]
        assert seed.keys()==r['final'].keys()
        assert all(seed[k]==v for k,v in r['final'].items() if k not in ('slot4','undo4'))
        assert r['clean']['slot_sha256']==r['final']['slot4']!=seed['slot4']
    else:
        assert r['status']=='FAIL' and 'error' in r
        if boots>1:
            assert seq[:3]==['BOOT FeatherOS ARM926 versatilepb',SAVE,'BOOT FeatherOS ARM926 versatilepb']
            assert faults and 'Data Abort' in trace
    return dict(status=r['status'],boots=boots,abort=faults,replies=replies,serial=seq)

def one(dest,mode,selected=None):
    d=load(dest/'summary.json')
    assert d['build']['kernel.elf']==ELF and d['build']['feather.gba']==ROM and d['unchanged']
    assert d['script']==SOURCE[mode]
    assert list(d['cases'])==([selected] if selected else NAMES)
    cases=d['cases']
    passed=sum(v['status']=='PASS' for v in cases.values())
    assert d['status']==('PASS' if passed==len(cases) else 'FAIL')
    logs=list(dest.rglob('serial.log'))
    assert len(logs)==(2 if selected else 18)
    rows={}
    for key,r in cases.items():
        if '-mid-' in key:
            rows[key]=read_case(dest,key,mode,r,d['seed']['banks'])
    return dict(status=d['status'],passed=passed,total=len(cases),boots=len(logs),mixed=rows,
                second_boot=sum(r['boots']>1 for r in rows.values()),
                failed=[key for key,row in cases.items() if row['status']!='PASS'])

def verify(dest):
    check_source()
    rows={}
    for mode in SOURCE:
        rows['full-'+mode]=one(dest/'full'/mode,mode)
    for target in TARGETS:
        for mode in SOURCE:
            name=target+'-'+mode
            rows[name]=one(dest/'selected'/name,mode,target)
    for k,v in rows.items():
        print(k,v['status'],f"{v['passed']}/{v['total']}",'二次启动',v['second_boot'])
    if (dest/'index.json').exists():assert load(dest/'index.json')==rows
    return rows

if __name__=='__main__':
    if not __debug__:sys.exit('请勿禁用 Python 断言')
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--input',type=Path,default=HERE)
    ap.add_argument('--index',action='store_true',help='首次整理时另存索引，不覆盖既有文件')
    args=ap.parse_args()
    rows=verify(args.input)
    if args.index:
        with (args.input/'index.json').open('x',encoding='utf8') as f:
            json.dump(rows,f,ensure_ascii=False,indent=2)
    print('已核对两份脚本、单个函数的差异、原始失败和每次启动的证据。')
    if any(v['status']!='PASS' for k,v in rows.items() if k.endswith('fixed')):
        sys.exit(1)
