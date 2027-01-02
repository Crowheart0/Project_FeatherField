#!/usr/bin/python3
"""仅供旧内核 e09e0370 的原顺序试验复验。每个子进程独占临时盘。
旧流程可能导致 QEMU 内部出现二次 BOOT，任何实测失败都会保留并返回非零。
"""
from pathlib import Path
import argparse
import hashlib
import json
import subprocess
import sys
import check_replay as refs

def main():
    if not __debug__:sys.exit('请勿关闭断言')
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',required=True,type=Path)
    parser.add_argument('--only',choices=['full',*refs.TARGETS])
    parser.add_argument('--mode',choices=('old','fixed'))
    args=parser.parse_args()
    refs.check_source()
    root=Path.cwd().resolve()
    out=args.out.resolve()
    if out.is_relative_to(root) or out.is_relative_to(refs.HERE):
        raise ValueError('请使用工程和证据包以外的输出目录')
    sys.path.insert(0,str(root/'scripts'))
    import build_stamp
    artifacts=build_stamp.artifacts(root)
    if not build_stamp.current(root) or artifacts['kernel.elf']!=refs.ELF or artifacts['feather.gba']!=refs.ROM:
        raise RuntimeError('需要原版 e09e0370 / db4570b8。新版本请使用上一级 run_all.py。')
    out.mkdir(parents=True,exist_ok=False)
    results={}
    for name in ['full',*refs.TARGETS]:
        if args.only and args.only!=name:continue
        for mode in refs.SOURCE:
            if args.mode and args.mode!=mode:continue
            dest=(out/'full'/mode) if name=='full' else (out/'selected'/(name+'-'+mode))
            cmd=[sys.executable,'-B',str(refs.HERE/mode/'run2.py'),'--out',str(dest)]
            if name!='full':cmd+=['--case',name]
            print(name,mode,flush=True)
            code=subprocess.run(cmd,cwd=root).returncode
            results[name+'-'+mode]=dict(returncode=code)
            (out/'commands.json').write_text(json.dumps(results,indent=2)+'\n')
    if not (args.only or args.mode):refs.verify(out)
    return int(any(v['returncode'] for v in results.values()))

if __name__=='__main__':raise SystemExit(main())
