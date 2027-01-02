#!/usr/bin/python3
"""在工程根目录核对断点布局。负例只替换解析函数的文本输入，不写 ELF、源码或磁盘。"""
import argparse
import json
from pathlib import Path
import subprocess
import sys
from unittest.mock import patch
import layout
ROOT=Path.cwd()
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'scripts'))
import build_stamp

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path)
    args=parser.parse_args()
    if not __debug__ or not build_stamp.current(ROOT):
        sys.exit('请启用断言并在当前已构建的工程根目录运行')
    if args.out and (args.out.exists() or args.out.resolve().is_relative_to(ROOT)):
        sys.exit('请指定工程外不存在的新文件')
    build=build_stamp.artifacts(ROOT)
    snapshot=build_stamp.inputs(ROOT)
    actual={k:f'{pc:#x} {op}' for k,(pc,op) in layout.inspect_layout(ROOT,build).items()}
    assert json.loads((HERE/'approved-layouts.json').read_text())[build['kernel.elf']]==actual
    result=dict(accepted=actual,rejected={},build=build)
    def reject(name,override=None):
        try:layout.inspect_layout(ROOT,override or build)
        except ValueError as exc:
            result['rejected'][name]=str(exc)
            return
        raise AssertionError('解析器错误接受了 '+name)
    reject('unknown-elf',dict(build,**{'kernel.elf':'0'*64}))
    reject('wrong-rom',dict(build,**{'feather.gba':'0'*64}))
    header=(ROOT/'src/kernel/services.h').read_text()
    assert '0x01200000' in header
    with patch.object(Path,'read_text',return_value=header.replace('0x01200000','0x01100000')):
        reject('wrong-rollback-address')
    source=subprocess.check_output
    for label,fn in (
        ('no-copy-symbol',lambda text:text.replace(' T memcpy\n',' T copy_missing\n')),
        ('wrong-commit-instruction',lambda text:text.replace('e7843985','00000000')),
        ('missing-retire',lambda text:text.replace('e5883000','00000000')),
        ('unknown-copy-loop',lambda text:text.replace('e5e3c001','00000000')),
        ('wrong-call-target',lambda text:text.replace('<memcpy>','<other>'))):
        with patch.object(layout.subprocess,'check_output',side_effect=lambda *a,**kw:fn(source(*a,**kw))):
            reject(label)
    assert len(result['rejected'])==8 and build_stamp.artifacts(ROOT)==build
    assert build_stamp.inputs(ROOT)==snapshot and build_stamp.current(ROOT)
    result['unchanged']=True
    result['status']='PASS'
    if args.out:
        with args.out.open('x',encoding='utf-8') as f:json.dump(result,f,ensure_ascii=False,indent=2)
    print('PASS 已识别本次构建的 12 个位置，拒绝 8 种不匹配输入。')

if __name__=='__main__':main()
