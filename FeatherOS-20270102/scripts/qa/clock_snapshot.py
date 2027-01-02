#!/usr/bin/python3
"""在 F5 和 F9 之间跨越真实指令回绕，再从恢复的旧相位重过同一边界。
在已构建的工程根目录执行 python3 -B scripts/qa/clock_snapshot.py --out 新证据目录。
"""
import argparse
from pathlib import Path
import re
import struct
import subprocess
import sys
import tempfile
import time
import traceback
from unittest.mock import patch

import clock_edges as edges
from clock_edges import check, save, sha, symbol

# Only re-arm the clock_edges diagnostic after a return to the field.
# The stored and running VM bytes are observed through QMP, never written.
PROBE = '#define __wrap_gba_read sample_scan\n'+edges.PROBE+r'''
#undef __wrap_gba_read
const unsigned probe_offsets[] = {
    offsetof(Gba,instructions), offsetof(Gba,io)+6, offsetof(Gba,ewram)
};
uint32_t __wrap_gba_read(Gba *g,uint32_t a,unsigned n) {
    if(g==&game && mode==3 && a==0x04000006u && n==2 && SAMPLE(phase)==PLAY)
        mode=0;
    return sample_scan(g,a,n);
}
'''

def exercise(out,tmp,elf,result):
    from qemu_session import Session
    from device_audit import ready,capture
    from qa.device import snap
    from run import command
    live,saved,offsets=(symbol(elf,k) for k in ('game','saved','probe_offsets'))
    def launch(**kw):
        args=command(**kw)
        args[args.index('-kernel')+1]=str(elf)
        return args
    with patch('qemu_session.command',launch), Session(out) as s:
        ready(s)
        def read(address,fmt):
            buf=tmp/'memory.bin'
            s.qmp('pmemsave',val=address,size=struct.calcsize(fmt),filename=str(buf))
            return struct.unpack(fmt,buf.read_bytes())
        ins,phase,ram=read(offsets,'<III')
        s.state_address=live+ram
        check(s.state()['magic']==0x46454154,'临时内核布局与实际游戏不符')
        def pair(vm):
            return dict(ins=read(vm+ins,'<I')[0],offset=read(vm+phase,'<B')[0])
        s.start_field()
        s.press('down')
        before=snap(s)
        checkpoint=result['saved']=pair(saved)
        check(before['phase']==1 and before['selection']==1 and before['energy']==9 and
              checkpoint['offset']==0,'F5 未保存第一生境或相位初值异常')
        def in_target():
            st=s.state()
            check(st['phase']==4 and st['focus_stage']==0,'意外离开第一段对焦')
            lo,hi=s.focus_target(st)
            return lo+2<=st['focus_pos']<hi-2
        for i in (1,2):
            row=result['cycles'][str(i)]={}
            s.start_watch(wanted=4)
            time.sleep(.25)
            s.until(in_target,timeout=18)
            s.key('z',80)
            s.until(lambda:s.log().count('PROBE SCAN COMPLETE\n')==i,timeout=18)
            lines=re.findall(r'^SCAN (\w+) (.+)$',s.log(),re.M)
            check(len(lines)==4*i,'每轮均应独立取得四份扫描样本')
            row['scan']={label:{k:int(v) for k,v in (a.split('=') for a in rest.split())}
                         for label,rest in lines[-4:]}
            edges.verify('wrap',row)
            row['crossed']=pair(live)
            check(row['crossed']['offset']==64 and pair(saved)==checkpoint,'相位错误或快照随运行改变')
            capture(s,f'crossed-{i}')
            if i==1:
                back=snap(s,True)
                row['restored']=pair(live)
                for key in ('phase','selection','region','energy','seen','score','record_count'):
                    check(back[key]==before[key],f'F9 未正确恢复 {key}')
                check(row['restored']['offset']==0 and pair(saved)==checkpoint,'F9 未恢复旧相位')
                check(checkpoint['ins']<=row['restored']['ins']<checkpoint['ins']+2**28,
                      'F9 未恢复指令计数或观测超时')
                capture(s,'restored')
            else:
                photo=s.lock_focus()
                check(photo['seen']==2 and photo['score']==7 and photo['energy']==7 and
                      photo['record_count']==1,'重过边界后拍照或扣费异常')
                result['photo']={k:photo[k] for k in ('seen','score','energy','record_count')}
                capture(s,'photo')
        check('FAULT code=' not in s.log() and 'SELFTEST failures=0\n' in s.log(),'内核故障')

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,required=True)
    root=Path.cwd().resolve()
    out=parser.parse_args().out.resolve()
    sys.path.insert(0,str(root/'scripts'))
    from build_stamp import current,artifacts
    from run import ROOT
    check(__debug__ and root==ROOT and current(root),'请先构建完整工程，禁止禁用断言')
    check(not out.is_relative_to(root),'请使用工程目录以外的新证据目录')
    out.mkdir(parents=True,exist_ok=False)
    result={'status':'FAIL','script':sha(Path(__file__)),'clock_edges':sha(Path(edges.__file__)),
            'artifacts':artifacts(root),'cycles':{},
            'qemu':subprocess.check_output(['qemu-system-arm','--version'],text=True).splitlines()[0],
            'expected':'F5 相位 0 → 跟焦回绕 64 → F9 回到 0 → 重放回绕 64。两次均不多走一拍。'}
    try:
        with tempfile.TemporaryDirectory(prefix='feather-snap-clock-') as temp:
            tmp=Path(temp)
            with patch.object(edges,'PROBE',PROBE):
                elf=edges.build(root,tmp,'wrap')
            result['kernel_sha256']=sha(elf)
            exercise(out,tmp,elf,result)
        result['build_unchanged']=current(root) and artifacts(root)==result['artifacts']
        check(result['build_unchanged'],'构建产物发生改变')
        result['status']='PASS'
    except Exception:
        result['error']=traceback.format_exc()
        traceback.print_exc()
    save(out/'summary.json',result)
    print(result['status'],result.get('saved'),result.get('photo'))
    return int(result['status']!='PASS')

if __name__=='__main__':
    raise SystemExit(main())
