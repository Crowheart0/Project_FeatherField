#!/usr/bin/python3
"""写监视点和执行断点的 A/B 核对。从构建目录执行。
--mode repaired 仅验证修复流程。--mode paired 同盘对照两种流程，
只在自有临时盘中运行。原流程可能出现 Data Abort，失败保留并返回非零。
"""
import argparse
import hashlib
import shutil
from pathlib import Path
import os
import re
import subprocess
import sys
import tempfile
import time
import traceback
import save_phase as p

def observe(folder,row):
    trace=folder/'keys'/'diagnostic.log'
    text=trace.read_text(errors='replace') if trace.exists() else ''
    serial=folder/'keys'/'serial.log'
    boot=serial.read_text(errors='replace') if serial.exists() else ''
    row['boot_count']=boot.count('BOOT FeatherOS ARM926')
    row['selftests']=boot.count('SELFTEST failures=0\n')
    row['reported_watch']='gdbstub_hit_watchpoint' in text
    row['abort']=re.findall(r'DFSR (0x[0-9a-fA-F]+) DFAR (0x[0-9a-fA-F]+)',text)
    row['serial_events']=[v for v in boot.splitlines() if v.startswith(('BOOT ','EVENT ','FAULT '))]
    if trace.exists():row['trace_sha256']=p.sha(trace.read_bytes())

def collect(report):
    return {mode:dict(runs=len(rows),passed=sum(item['status']=='PASS' for item in rows),
                      reported=sum(item['reported_watch'] for item in rows),
                      repeated_boot=sum(item['boot_count']>1 for item in rows),
                      arm_abort=sum(bool(item['abort']) for item in rows))
            for mode in report['modes']
            for rows in [[v for v in report['cases'].values() if v['protocol']==mode]]}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',required=True,type=Path)
    parser.add_argument('--rounds',type=int,default=3)
    parser.add_argument('--mode',choices=('paired','repaired'),default='repaired')
    parser.add_argument('--stage',choices=tuple(p.WATCH))
    parser.add_argument('--order',choices=('f5-f9','f9-f5'))
    args=parser.parse_args()
    p.check(__debug__ and args.rounds>0 and p.ROOT==p.rb.BUILD_ROOT and p.current(p.ROOT),
            '请在已构建的工程根目录中启用断言，轮数需大于零')
    out=args.out.resolve()
    p.check(not out.is_relative_to(p.ROOT),'请指定工程外新目录')
    report=dict(script=p.sha(Path(__file__).read_bytes()),helper=p.sha(Path(p.__file__).read_bytes()),
                layout=p.sha(Path(p.layout.__file__).read_bytes()),build=p.artifacts(p.ROOT),
                qemu=subprocess.check_output(['qemu-system-arm','--version'],text=True).splitlines()[0],
                rounds=args.rounds,stages=[args.stage] if args.stage else list(p.WATCH),
                orders=[args.order] if args.order else ['f5-f9','f9-f5'],
                modes=['legacy','repaired'] if args.mode=='paired' else ['repaired'],
                pcs=p.verify_elf(),seed={},cases={})
    out.mkdir(parents=True,exist_ok=False)
    with tempfile.TemporaryDirectory(prefix='ff-mix-') as tmp:
        base=Path(tmp)/'seed.ram'
        p.seed(base,out/'seed',report['seed'])
        for n in range(1,args.rounds+1):
            modes=report['modes'] if n%2 else list(reversed(report['modes']))
            for stage in report['stages']:
                for keys in report['orders']:
                    for mode in modes:
                        name=f'{n:02d}-{stage}-{keys}-{mode}'
                        folder=out/name
                        row=report['cases'][name]=dict(protocol=mode,round=n,stage=stage,status='FAIL')
                        try:
                            with tempfile.TemporaryDirectory(prefix='ff-mix-') as td:
                                trial=Path(td)/'trial.ram'
                                shutil.copyfile(base,trial)
                                p.check(p.hashes(p.bg.banks(trial))==report['seed']['banks'],'盘副本内容变化')
                                p.hotkeys(trial,folder,row,stage,keys.split('-'),legacy=(mode=='legacy'))
                                row['status']='PASS'
                        except Exception:
                            row['error']=traceback.format_exc()
                            traceback.print_exc()
                        observe(folder,row)
                        p.check(p.hashes(p.bg.banks(base))==report['seed']['banks'],'基准盘发生变化')
                        report['counts']=collect(report)
                        p.dump(out/'summary.json',report)
                        print(name,row['status'],'BOOT',row['boot_count'],'watch',row['reported_watch'],
                              'abort',row['abort'],flush=True)
    report['unchanged']=p.current(p.ROOT) and report['build']==p.artifacts(p.ROOT)
    success=report['unchanged'] and all(r['status']=='PASS' for r in report['cases'].values())
    report['status']='PASS' if success else 'FAIL'
    p.dump(out/'summary.json',report)
    print(report['counts'])
    return int(not success)

if __name__=='__main__':raise SystemExit(main())

