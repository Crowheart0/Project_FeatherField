#!/usr/bin/python3
"""在同版内核的临时链接中比较扫描行、指令回绕和真实卡带的二次对焦。
先构建工程，再在工程根目录执行 python3 -B scripts/qa/clock_edges.py --out 新证据目录。
"""
import argparse
import ast
import hashlib
import json
from pathlib import Path
import re
import struct
import subprocess
import sys
import tempfile
import time
import traceback
import wave
from unittest.mock import patch

# The linker redirects only calls to gba_read. Always return the real bus result.
# Move only the instruction epoch (by whole 228-line frames) once per process.
# No GameState write, simulated key, injected scene or patched ROM is involved.
PROBE = r'''
#include "platform.h"
#include "rules.h"
#include <stddef.h>
extern Gba game;
extern uint32_t __real_gba_read(Gba *,uint32_t,unsigned);
enum { LINE=256, PERIOD=228*256, TAIL=64*256, TARGET=0x0203ff00 };
#define SAMPLE(member) __real_gba_read(g,0x02000000u+offsetof(GameState,member),4)
typedef struct {
    unsigned ins,line,phase,ticks,focus,left,pos,energy,inputs,dma,audio,high;
} Sample;
static Sample first,prev,cross;
static unsigned mode,base;
static Sample watch(Gba *g,unsigned line) {
    Sample row={g->instructions,line,SAMPLE(phase),SAMPLE(game_ticks),SAMPLE(focus_ticks),
                SAMPLE(follow_left),SAMPLE(focus_pos),SAMPLE(energy),SAMPLE(input_count),
                g->dma_remaining,audio_count(),__real_gba_read(g,0x04000004u,4)>>16};
    return row;
}
#define SHOW(x) uart_puts(" " #x "=");uart_num(r.x)
static void output(const char* type,Sample r) {
    uart_puts("SCAN ");uart_puts(type);
    SHOW(ins);SHOW(line);SHOW(phase);SHOW(ticks);SHOW(focus);SHOW(left);SHOW(pos);
    SHOW(energy);SHOW(inputs);SHOW(dma);SHOW(audio);SHOW(high);uart_puts("\n");
}
uint32_t __wrap_gba_read(Gba *g,uint32_t a,unsigned n) {
    uint32_t value=__real_gba_read(g,a,n);
    if(g!=&game || a!=0x04000006u || n!=2 || mode==3) return value;
    if(!mode) {
        if(value<8 || value>12 || SAMPLE(phase)!=FOCUS || SAMPLE(focus_stage)!=1 ||
           (SAMPLE(focus_ticks)&3u)!=3 || SAMPLE(follow_left)<30 || SAMPLE(render_busy)
           || g->dma_remaining || g->io[0x130]!=255 || g->io[0x131]!=3)return value;
        unsigned offset=g->instructions%PERIOD;
        base=0u-TAIL-(TEST_WRAP?0u:PERIOD);
        g->instructions=base+offset;
        first=prev=watch(g,value);
        mode=1;
        if(TEST_DMA) {
            /* The scratch halfword is outside EWRAM BSS. DMA has fixed source
               and destination and uses the ordinary 2048-unit scheduling slices. */
            gba_write(g,0x040000d4,0x02000000,4);
            gba_write(g,0x040000d8,TARGET,4);
            gba_write(g,0x040000dc,0x81400000u,4);
            if(g->dma_remaining!=65536u)uart_puts("PROBE DMA ERROR\n");
        }
    } else if(mode==1) {
        if((unsigned)(g->instructions-base)<(TEST_NATURAL?PERIOD:TAIL))prev=watch(g,value);
        else {cross=watch(g,value);mode=2;}
    } else {
        Sample after=watch(g,value);
        mode=3;
        output("seed",first);output("before",prev);output("at",cross);output("after",after);
        if(TEST_DMA) {
            unsigned v=__real_gba_read(g,TARGET,2);
            uart_puts((v==0x4154 && !g->dma_remaining)?"PROBE DMA OK\n":"PROBE DMA ERROR\n");
        }
        uart_puts("PROBE SCAN COMPLETE\n");
    }
    return value;
}
'''

def check(ok, message):
    if not ok:
        raise AssertionError(message)

def sha(file):
    return hashlib.sha256(file.read_bytes()).hexdigest()

def save(path, data):
    path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf8')

def symbol(elf, name):
    symbols=subprocess.check_output(['arm-none-eabi-nm',str(elf)],text=True)
    return int(re.search(r'^([0-9a-fA-F]+) [A-Za-z] '+name+r'$',symbols,re.M)[1],16)

def build(root, tmp, name):
    elf=tmp/'scan.elf'
    source=tmp/'scan.c'
    source.write_text(PROBE,encoding='ascii')
    spec=ast.parse((root/'scripts/build.py').read_text())
    src=next(ast.literal_eval(i.value) for i in ast.walk(spec)
             if isinstance(i,ast.Assign) and getattr(i.targets[0],'id','')=='src')
    args=['arm-none-eabi-gcc','-mcpu=arm926ej-s','-marm','-O2','-std=c99',
          '-ffreestanding','-fno-builtin','-Wall','-Wextra','-Werror','-DGAME_RULES_KERNEL',
          '-DTEST_WRAP='+str(int(name.startswith('wrap'))),
          '-DTEST_NATURAL='+str(int(name=='natural')),
          '-DTEST_DMA='+str(int(name=='wrap-dma')),
          '-Isrc/gba','-Isrc/kernel','-Ibuild','-Isrc/game','-nostdlib',
          '-Wl,-z,noexecstack','-Wl,--wrap=gba_read','-Wl,-T,src/kernel/link.ld',
          *src,str(source),'-lgcc','-o',str(elf)]
    subprocess.run(args,cwd=root,check=True)
    return elf

def run_probe(folder,tmp,elf,row):
    from qemu_session import Session
    from device_audit import ready,capture
    from qa.device import snap
    from run import command
    view=symbol(elf,'game_state_view')
    def launch(**kw):
        args=command(**kw)
        args[args.index('-kernel')+1]=str(elf)
        return args
    with patch('qemu_session.command',launch), Session(folder) as s:
        ready(s)
        buf=tmp/'view.bin'
        s.qmp('pmemsave',val=view,size=4,filename=str(buf))
        s.state_address=struct.unpack('<I',buf.read_bytes())[0]
        check(s.state()['magic']==0x46454154,'临时内核的状态地址不符')
        s.start_field()
        s.press('down')
        start=s.state()
        check(start['region']==0 and start['day']==1 and start['habitat']==start['location']==0 and
              start['selection']==1 and not start['assist'],'南汇未选择第一生境的白头鹎')
        s.start_watch(wanted=4)
        time.sleep(.25)
        def first_stage():
            st=s.state()
            check(st['phase']==4 and not st['focus_stage'],'意外离开第一段对焦')
            lo,hi=s.focus_target(st)
            return lo+2<=st['focus_pos']<hi-2
        s.until(first_stage,timeout=18)
        s.key('z',80)
        s.until(lambda:'PROBE SCAN COMPLETE\n' in s.log(),timeout=18)
        rows={label:{k:int(v) for k,v in (item.split('=') for item in rest.split())}
              for label,rest in re.findall(r'^SCAN (\w+) (.+)$',s.log(),re.M)}
        row['scan']=rows
        check(set(rows)=={'seed','before','at','after'},'缺少完整扫描行读数')
        saved=snap(s)
        time.sleep(.2)
        capture(s,'focused')
        s.tap_to_phase('x',1)
        escaped=s.state()
        restored=snap(s,True)
        check(restored['phase']==4 and restored['focus_stage']==1,'未回到二段对焦')
        photo=s.lock_focus()
        final=s.state()
        fields=('phase','energy','seen','score','focus_stage','follow_left','input_count','record_count')
        row['play']={k:{f:v[f] for f in fields} for k,v in
                     [('saved',saved),('escaped',escaped),('restored',restored),('photo',final)]}
        check(saved['phase']==4 and 0<saved['follow_left']<=84 and saved['energy']==9,'未建立二段对焦')
        check(not escaped['seen'] and escaped['energy']==8,'取消时体力状态错误')
        check(restored['energy']==9 and abs(saved['follow_left']-restored['follow_left'])<=4,
              '恢复后对焦进度偏移过大')
        # Slot 1 is the two-energy bulbul in the initial habitat. Unlike the
        # TRACK-01 egret this route does not pay a cross-habitat surcharge.
        check(photo['seen']==2 and final['record_count']==1 and final['energy']==7 and final['score']==7,
              ('照片或扣费错误',row['play']))
        s.until(lambda:not any(s.stats().get(k,1) for k in ('kmask','iq','kq')))
        capture(s,'after-shot')
    log=(folder/'serial.log').read_text(errors='replace')
    check('SELFTEST failures=0\n' in log and 'FAULT code=' not in log,'自测失败或内核故障')
    check('PROBE DMA ERROR' not in log and (folder.name!='wrap-dma' or 'PROBE DMA OK' in log),
          'DMA 未完成或目标错误')
    stats=[dict((k,int(v))for k,v in (x.split('=') for x in l.split()[1:]))
           for l in log.splitlines() if l.startswith('STAT ') and ' seen=' in l]
    check(len(stats)>1 and all(b['audio']>a['audio'] and b['playing'] and not b['fault']
                               for a,b in zip(stats,stats[1:])),'音频计数停顿或异常')
    with wave.open(str(folder/'audio.wav')) as wav:
        row['audio_frames']=wav.getnframes()
        check(row['audio_frames']>wav.getframerate() and any(wav.readframes(row['audio_frames'])),
              '虚拟声卡输出为空')

def verify(name,row):
    reads=row['scan']
    seed,prev,at,after=(reads[k]for k in ('seed','before','at','after'))
    expect_tick=int(name=='natural')
    base=(-(64*256)-(0 if name.startswith('wrap') else 228*256))&0xffffffff
    expected={label:(((r['ins']-base)&0xffffffff)//256)%228 for label,r in reads.items()}
    row['expected_lines']=expected
    row['actual_delta']={k:after[k]-prev[k] for k in ('ticks','focus','pos','left','inputs','energy')}
    check(8<=seed['line']<=12 and prev['focus']%4==3,'未在预定扫描行取样')
    check(prev['line']==(227 if expect_tick else 63) and expected['at']==(0 if expect_tick else 64),
          '相邻扫描行样本不够精确')
    check((prev['ins']>at['ins'])==name.startswith('wrap'),'未跨过预定的指令计数边界')
    check(all(r['line']==r['high'] and r['phase']==4 and not r['dma'] for r in reads.values()),
          'VCOUNT 半字与字不一致或仍在 DMA')
    check(all(r['inputs']==prev['inputs'] and r['energy']==prev['energy'] for r in reads.values()),
          '边界出现额外按键或体力消耗')
    check(all(r['line']==expected[k] for k,r in reads.items()) and
          after['focus']==prev['focus']+expect_tick and after['ticks']==prev['ticks']+expect_tick and
          after['left']==prev['left']-expect_tick and abs(after['pos']-prev['pos'])==expect_tick,
          ('扫描行或二段对焦与连续 64 位参考计数不符',row['expected_lines'],row['actual_delta']))

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    modes=['control','natural','wrap','wrap-dma']
    parser.add_argument('--case',choices=modes)
    parser.add_argument('--root',type=Path,default=Path.cwd())
    parser.add_argument('--out',type=Path,required=True)
    args=parser.parse_args()
    root=args.root.resolve()
    out=args.out.resolve()
    sys.path.insert(0,str(root/'scripts'))
    from build_stamp import artifacts,current
    from run import ROOT
    check(__debug__ and ROOT==root and current(root),'请先构建完整工程，禁止禁用断言')
    check(not out.is_relative_to(root),'请使用工程目录以外的新证据目录')
    check(symbol(root/'build/game.elf','__bss_end')<=0x203ff00,'DMA 目标已被占用')
    out.mkdir(parents=True,exist_ok=False)
    summary={'script':sha(Path(__file__)),'artifacts':artifacts(root),
             'qemu':subprocess.check_output(['qemu-system-arm','--version'],text=True).splitlines()[0],
             'purpose':'按真实按键进入二次对焦，将指令计数按整帧平移，核对最后 64 行的 VCOUNT、跟焦、快照和音频。',
             'expected':'仅自然帧尾应推进一个游戏步，指令计数从最大值归零时仍应连续；DMA 不改变该判定。',
             'checks':{}}
    for name in ([args.case] if args.case else modes):
        folder=out/name
        folder.mkdir()
        row=summary['checks'][name]={'status':'FAIL'}
        try:
            with tempfile.TemporaryDirectory(prefix='feather-clock-') as d:
                tmp=Path(d)
                elf=build(root,tmp,name)
                row['kernel_sha256']=sha(elf)
                run_probe(folder,tmp,elf,row)
                verify(name,row)
            row['status']='PASS'
        except Exception:
            row['error']=traceback.format_exc()
            (folder/'error.txt').write_text(row['error'],encoding='utf8')
            traceback.print_exc()
        print(name,row['status'],row.get('scan',{}),row.get('actual_delta'),flush=True)
        save(out/'summary.json',summary)
    summary['build_unchanged']=current(root) and artifacts(root)==summary['artifacts']
    ok=summary['build_unchanged'] and all(r['status']=='PASS'for r in summary['checks'].values())
    summary['status']='PASS' if ok else 'FAIL'
    save(out/'summary.json',summary)
    return 0 if ok else 1

if __name__=='__main__':
    raise SystemExit(main())

