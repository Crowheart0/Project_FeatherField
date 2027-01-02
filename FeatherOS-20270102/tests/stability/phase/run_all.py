#!/usr/bin/python3
"""从构建工程根目录执行，从零建立一份独立证据目录。
python3 -B tests/stability/phase/run_all.py --out 全新目录 --kernel 64位SHA --rom 64位SHA
已有登记的构建可省略 --kernel 和 --rom。新增登记只写入输出中的工具副本。
"""
import argparse
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import time
import layout

HERE=Path(__file__).resolve().parent
ROOT=Path.cwd().resolve()
sys.path.insert(0,str(ROOT/'scripts'))
from build_stamp import current,artifacts

def check(value,message):
    if not value:raise RuntimeError(message)

def dump(path,data):
    path.write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')

def register(out,kernel,rom):
    check(__debug__ and current(ROOT),'缺少新鲜的构建，或 Python 断言被关闭')
    build=artifacts(ROOT)
    pair=(build['kernel.elf'],build['feather.gba'])
    if kernel is None and rom is None:
        layout.approve(build)
    else:
        check(pair==(kernel,rom),'内核或卡带完整 SHA-256 与指定值不符')
    check(all(re.fullmatch('[0-9a-f]{64}',k) for k in pair),'构建 SHA 摘要格式异常')
    if pair[0] in layout.KNOWN:
        layout.approve(build)
    layout.KNOWN[pair[0]]=pair[1]
    pcs={name:f'{pc:#x} {op}' for name,(pc,op) in layout.inspect_layout(ROOT,build).items()}
    maps=json.loads((HERE/'approved-layouts.json').read_text(encoding='utf-8'))
    if pair[0] in maps:
        check(maps[pair[0]]==pcs,'已知构建的指令和登记不符')
    maps[pair[0]]=pcs
    check(all((ROOT/'scripts/qa'/file).is_file() for file in ('bank_guard.py','rollback.py','device.py')),
          '缺少脚本依赖')
    check(current(ROOT) and artifacts(ROOT)==build,'解析 ELF 时构建发生变化')
    check(not out.is_relative_to(ROOT) and not out.is_relative_to(HERE),'输出必须在工程、输入工具目录外')
    out.mkdir(parents=True,exist_ok=False)
    for name in ('run_all.py','layout.py','save_phase.py','repeat_phase.py','mixed_compare.py','check_phase.py','check_layout.py'):
        shutil.copyfile(HERE/name,out/name)
    for name in ('baseline','observations'):
        if (HERE/name).is_dir():
            for source in (HERE/name).rglob('*'):
                if source.is_file():
                    check(not source.is_symlink() and source.suffix in ('.txt','.json','.log','.png'),
                          '不复制未识别的历史证据文件')
                    target=out/source.relative_to(HERE)
                    target.parent.mkdir(parents=True,exist_ok=True)
                    shutil.copyfile(source,target)
    dump(out/'builds.json',layout.KNOWN)
    dump(out/'approved-layouts.json',maps)
    subprocess.run([sys.executable,'-B',out/'check_layout.py','--out',out/'layout-test.json'],cwd=ROOT,check=True)
    print(json.dumps(dict(build=build,pcs=pcs),indent=2),flush=True)
    return build

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--kernel')
    parser.add_argument('--rom')
    parser.add_argument('--prepare-only',action='store_true',help='仅验证并复制脚本，不启动 QEMU')
    args=parser.parse_args()
    out=args.out.resolve()
    build=register(out,args.kernel,args.rom)
    if args.prepare_only:
        print('预检已通过，尚未运行 QEMU。')
        return 0
    report=dict(build=build,status='RUNNING',jobs={})
    dump(out/'run.json',report)
    for name,cmd in [
        ('phase',['save_phase.py','--out',out/'evidence']),
        ('controls',['repeat_phase.py','--out',out/'controls']),
        ('mixed',['mixed_compare.py','--out',out/'mixed','--rounds','3']),
        ('check',['check_phase.py','--evidence',out/'evidence','--controls',out/'controls','--mixed',out/'mixed'])]:
        check(current(ROOT) and artifacts(ROOT)==build,'构建发生变化，停止新批次')
        start=time.monotonic()
        with (out/(name+'.log')).open('w',encoding='utf-8') as log:
            process=subprocess.Popen([sys.executable,'-B',out/cmd[0],*cmd[1:]],cwd=ROOT,text=True,
                                      stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
            for line in process.stdout:
                log.write(line)
                log.flush()
                print(line,end='',flush=True)
            rc=process.wait()
        report['jobs'][name]=dict(returncode=rc,seconds=round(time.monotonic()-start,2))
        dump(out/'run.json',report)
    report['unchanged']=current(ROOT) and artifacts(ROOT)==build
    ok=report['unchanged'] and all(not d['returncode'] for d in report['jobs'].values())
    report['status']='PASS' if ok else 'FAIL'
    dump(out/'run.json',report)
    print(report)
    return int(not ok)

if __name__=='__main__':raise SystemExit(main())
