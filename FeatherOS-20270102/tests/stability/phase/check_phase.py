#!/usr/bin/python3
"""离线核对随附的时序记录。复跑新目录可指定 --evidence。"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys
from PIL import Image
import layout

HERE=Path(__file__).resolve().parent
SAVE='EVENT SNAPSHOT SAVED'
RESTORE='EVENT SNAPSHOT RESTORED'
ACTIVE='0x554e4431'
MAGIC='0x53415645'
WATCH={'primary-mid':'0x11c0000','backup-mid':'0x13c0000'}
def stages(pc):
    return {
        'start':(pc['start'],pc['invalidate'],MAGIC,'0x0'),
        'copy-start':(pc['copy-start'],pc['backup-end'],MAGIC,'0x0'),
        'primary-copy':(pc['primary-copy'],pc['copy-end'],'0x0',ACTIVE),
        'precommit':(pc['precommit'],pc['published'],'0x0',ACTIVE),
        'published':(pc['published'],pc['retire'],MAGIC,ACTIVE),
        'primary-mid':(None,pc['precommit'],'0x0',ACTIVE),
        'backup-mid':(None,pc['invalidate'],MAGIC,'0x0'),
    }

def read(p):
    return json.loads(p.read_text(encoding='utf8'))

def sha(data):
    return hashlib.sha256(data).hexdigest()

def addresses(d):
    k=layout.approve(d['build'])
    assert d['layout']==sha((HERE/'layout.py').read_bytes())
    assert read(HERE/'approved-layouts.json')[k]==d['pcs']
    return {label:value.split()[0] for label,value in d['pcs'].items()}

def watch(d,case,stage,pcs,required=True):
    w=WATCH[stage]
    g=stages(pcs)[stage][1]
    assert d['entry']['pc'] in (pcs['copy-byte'],pcs['copy-next']) and d['entry']['watch']==w
    trace=(case/'diagnostic.log').read_text()
    assert 'Taking exception' not in trace
    reply=d['entry']['stop_reply']
    order=[f'Received: Z2,{w[2:]},1']
    if required:
        assert d['reported_watch'] and reply.startswith('T05')
        assert int(re.search(r'watch:([a-f0-9A-F]+);',reply)[1],16)==int(w,16)
        order+=['Received: c\n','gdbstub_hit_watchpoint',f'Sent: {reply}','gdbstub_io_got_ack']
    else:
        assert reply is None and not d['reported_watch'] and 'gdbstub_hit_watchpoint' not in trace
    order+=[f'Received: z2,{w[2:]},1',f'Received: Z1,{g[2:]},4']
    for token in order:
        assert token in trace,(stage,token)
        trace=trace.split(token,1)[1]

def disk(initial,after,restored=False):
    assert len(initial)==9 and initial.keys()==after.keys()
    for key in initial:
        if key not in ('slot4','undo4'):
            assert initial[key]==after[key],key
    assert (initial['slot4']==after['slot4'])==restored

def uart(d):
    return [v for v in (d/'serial.log').read_text().splitlines() if v.startswith('EVENT ')]

def verify(e):
    d=read(e/'summary.json')
    assert d['status']=='PASS' and d['unchanged']
    pcs=addresses(d)
    plan=stages(pcs)
    assert d['script']==sha((HERE/'save_phase.py').read_bytes())
    orig=d['seed']['banks']
    rows=d['cases']
    assert len(rows)==17 and all(v['status']=='PASS' for v in rows.values())
    t=rows['T02']
    assert t['after_f9']==[0x80610001]*4 and t['expired']['menu_screen']==10
    disk(orig,t['recovered'],True)
    disk(orig,t['final'])
    p=e/'T02/restore'
    assert t['events']==uart(p)==['EVENT ROLLBACK AVAILABLE 8',SAVE,'EVENT ROLLBACK SLOT 4',RESTORE]
    for key,png in [('fresh_screen','fresh-list.png'),('f9_screen','restored-list.png')]:
        with Image.open(p/png) as image:
            assert image.size==(640,480)
            assert sha(image.convert('RGB').crop((20,36,620,436)).tobytes())==t[key]==t['fresh_screen']
    assert t['cold']['habitat']==1 and t['cold']['seen']==0
    for name in ('precommit','published'):
        item=rows['T05-cut-'+name]
        cut=item['power_cut']
        assert (cut['pc'],cut['magic'],cut['undo'])==(plan[name][0],plan[name][2],ACTIVE)
        disk(orig,item['after'],name=='precommit')
        if name=='published':
            assert item['after']['slot4']==cut['slot_sha256'] and item['cold']['habitat']==1
        else:
            assert item['events']==['EVENT ROLLBACK AVAILABLE 8','EVENT ROLLBACK SLOT 4']
    for stage,(start,guard,magic,undo) in plan.items():
        for order,codes,events in [('f5-f9',[3,1],[SAVE,SAVE,RESTORE]),('f9-f5',[1,3],[SAVE,RESTORE,SAVE])]:
            label='T05-'+stage+'-'+order
            v=rows[label]
            case=e/label/'keys'
            assert v['entry']['magic']==magic and v['entry']['undo']==undo
            if stage in WATCH:watch(v,case,stage,pcs)
            else:assert v['entry']['pc']==start
            assert v['guard']['pc']==guard
            if stage!='precommit':
                assert v['mode']=='live' and v['ps2_guard']==v['ps2_retired']==codes
            else:
                assert v['mode']=='queued-at-store' and v['guard']['magic']==MAGIC
                assert v['entry']['slot_sha256']!=v['guard']['slot_sha256']==v['final']['slot4']
            assert v['clean']['pc']==pcs['retired'] and v['clean']['magic']==MAGIC and v['clean']['undo']=='0x0'
            assert v['clean']['slot_sha256']==v['final']['slot4']
            assert all(v[k]['events']==[SAVE] for k in ('entry','guard','clean'))
            assert v['events']==events==uart(case)
            assert v['settled']['phase']==13 and v['settled']['menu_screen'] in (0,1)
            assert v['list']==[0x80610001]*3+[0x80010000]
            disk(orig,v['final'])
            ps2=bytes(int(line.split()[1],16) for line in (case/'ps2.log').read_text().splitlines()
                      if line.startswith('PS2 '))
            assert bytes(codes) in ps2 and bytes(v['ps2_final']) in ps2
    logs=list(e.rglob('serial.log'))
    assert len(logs)==22,len(logs)
    for f in logs:
        log=f.read_text()
        assert log.count('BOOT FeatherOS ARM926')==1 and log.count('SELFTEST failures=0\n')==1
        assert not re.search('FAULT code=|fault=[1-9]',log)
        assert read(f.parent/'events.json')
    print('PASS  T02 1/1，T05 时序组合 14/14（含混合断点 4 组）、发布边界断电 2/2，共 22 次 QEMU 启动。')
    return d['build']

def verify_controls(folder,build):
    report=read(folder/'summary.json')
    assert report['status']=='PASS' and report['unchanged'] and report['build']==build
    pcs=addresses(report)
    assert report['script']==sha((HERE/'repeat_phase.py').read_bytes())
    assert report['helper']==sha((HERE/'save_phase.py').read_bytes())
    assert len(report['cases'])==6
    for i in range(1,4):
        for mode in ('running','watched'):
            key=f'{mode}-{i}'
            entry=report['cases'][key]
            path=folder/key/'keys'
            assert entry['status']=='PASS' and entry['events']==uart(path)==[SAVE,SAVE,RESTORE]
            disk(report['seed']['banks'],entry['final'])
            if mode=='running':
                assert entry['before_keys']==entry['after_keys']==0 and entry['codes']==[0x5a,3,1]
            else:
                assert entry['entry']['pc']==pcs['primary-copy'] and entry['guard']['pc']==pcs['copy-end']
                assert entry['ps2_guard']==[3,1]
    logs=list(folder.rglob('serial.log'))
    assert len(logs)==7
    for f in logs:
        log=f.read_text()
        assert log.count('BOOT FeatherOS ARM926')==1 and log.count('SELFTEST failures=0\n')==1
        assert not re.search('FAULT code=|fault=[1-9]',log)
    print('PASS  T05 主槽对照，不停机 3/3，复制前后断点 3/3。')

def verify_mixed(folder,build=None):
    report=read(folder/'summary.json')
    assert report['unchanged'] and (build is None or build==report['build'])
    assert report['script']==sha((HERE/'mixed_compare.py').read_bytes())
    assert report['helper']==sha((HERE/'save_phase.py').read_bytes())
    pcs=addresses(report)
    plan=stages(pcs)
    assert report['rounds']>0 and report['modes'] in (['legacy','repaired'],['repaired'])
    assert report['stages'] and set(report['stages'])<=set(WATCH)
    assert report['orders'] and set(report['orders'])<={'f5-f9','f9-f5'}
    if build is not None:
        assert set(report['stages'])==set(WATCH) and len(report['orders'])==2 and report['rounds']>=3
    expected={f'{n:02d}-{stage}-{order}-{mode}':(stage,order,mode) for n in range(1,report['rounds']+1)
              for stage in report['stages'] for order in report['orders'] for mode in report['modes']}
    assert expected.keys()==report['cases'].keys()
    failed=[]
    for name,(stage,order,mode) in expected.items():
        rec=report['cases'][name]
        assert rec['protocol']==mode and rec['stage']==stage and '-'.join(rec['keys'])==order
        path=folder/name/'keys'
        assert rec['trace_sha256']==sha((path/'diagnostic.log').read_bytes())
        log=(path/'serial.log').read_text()
        assert rec['boot_count']==log.count('BOOT FeatherOS ARM926')
        assert rec['selftests']==log.count('SELFTEST failures=0\n')
        if rec['status']!='PASS':
            failed.append((name,rec['boot_count'],rec['abort']))
            continue
        assert rec['boot_count']==rec['selftests']==1 and not rec['abort']
        assert not re.search('FAULT code=|fault=[1-9]',log)
        watch(rec,path,stage,pcs,mode=='repaired')
        _,guard,magic,undo=plan[stage]
        assert (rec['entry']['magic'],rec['entry']['undo'])==(magic,undo)
        assert rec['guard']['pc']==guard and rec['clean']['pc']==pcs['retired']
        assert rec['clean']['magic']==MAGIC and rec['clean']['undo']=='0x0'
        assert rec['clean']['slot_sha256']==rec['final']['slot4']
        codes=[3,1] if order=='f5-f9' else [1,3]
        assert rec['ps2_guard']==rec['ps2_retired']==codes
        raw=bytes(int(t.split()[1],16) for t in (path/'ps2.log').read_text().splitlines()
                  if t.startswith('PS2 '))
        assert bytes(codes) in raw and bytes(rec['ps2_final']) in raw
        assert rec['events']==uart(path)==[SAVE]+([SAVE,RESTORE] if order=='f5-f9' else [RESTORE,SAVE])
        assert all(rec[k]['events']==[SAVE] for k in ('entry','guard','clean'))
        assert rec['list']==[0x80610001]*3+[0x80010000] and rec['settled']['phase']==13
        disk(report['seed']['banks'],rec['final'])
    for mode in report['modes']:
        group=[rec for rec in report['cases'].values() if rec['protocol']==mode]
        counts=dict(runs=len(group),passed=sum(g['status']=='PASS' for g in group),
                    reported=sum(g['reported_watch'] for g in group),
                    repeated_boot=sum(g['boot_count']>1 for g in group),
                    arm_abort=sum(bool(g['abort']) for g in group))
        assert counts==report['counts'][mode]
        print(mode,counts)
    assert not failed and report['status']=='PASS',failed
    assert len(list(folder.rglob('serial.log')))==len(expected)+1

if __name__=='__main__':
    if not __debug__:sys.exit('请勿禁用 Python 断言')
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--evidence',type=Path,default=HERE/'evidence')
    parser.add_argument('--controls',type=Path)
    parser.add_argument('--mixed',type=Path)
    parser.add_argument('--only-mixed',type=Path)
    args=parser.parse_args()
    if args.only_mixed:
        verify_mixed(args.only_mixed)
        sys.exit(0)
    build=verify(args.evidence)
    controls=args.controls or args.evidence.parent/'controls'
    if args.controls or controls.is_dir():
        verify_controls(controls,build)
    mixed=args.mixed or args.evidence.parent/'mixed'
    if args.mixed or mixed.is_dir():
        verify_mixed(mixed,build)
    if args.evidence.resolve()==(HERE/'evidence').resolve() and (HERE/'observations').exists():
        for i in (1,2,3):
            p=HERE/'observations'/f'pilot{i}'
            assert read(p/'summary.json')['status']=='FAIL'
            assert read(p/'summary.json')['script']==sha((p/'probe.py.txt').read_bytes())
            assert (p/'serial.log').read_text().count('BOOT FeatherOS ARM926')==2
        print('另保留三次早期混合断点异常，原因未定，未计入上述通过项。')
