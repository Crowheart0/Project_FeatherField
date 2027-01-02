#!/usr/bin/env python3
"""FeatherOS 的独立系统边界检查。请在单独工作副本中先完成普通构建。"""
import argparse
import array
import ast
import hashlib
import json
import math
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


def check(ok, detail):
    if not ok:
        raise AssertionError(detail)


def save(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf8')


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def symbols(path):
    listing = subprocess.check_output(['arm-none-eabi-nm', '-S', str(path)], text=True)
    found = {}
    for line in listing.splitlines():
        parts = line.split()
        if len(parts) in (3, 4) and re.fullmatch(r'[a-fA-F0-9]+', parts[0]):
            found[parts[-1]] = (int(parts[0], 16), int(parts[1], 16) if len(parts) == 4 else None)
    return found


def layout(root):
    syms = symbols(root / 'build/game.elf')
    kernel = symbols(root / 'build/kernel.elf')
    base, n = syms['game_state']
    top = syms['__bss_end'][0]
    check(base == 0x02000000 and base + n <= top <= 0x0203fea0, (base, n, top))
    check(kernel['_stack_top'][0] < 0x00e00000, '内核栈碰到旧档')
    return dict(game_state=n, ewram_bss=top-base, ewram_spare=0x02040000-top,
                kernel_stack_gap_to_v2=0x00e00000-kernel['_stack_top'][0],
                gba_vm=kernel['game'][1], game_state_start=hex(base))


def once(source, old, new):
    check(source.count(old) == 1, '探针插入点不唯一或源码已经变化 ' + repr(old))
    return source.replace(old, new)


# 测量时钟来自 SP804。在游戏用不到的 EWRAM 尾部写入哨兵和传输目的字。
EDGE_MAIN = r"""
extern void edge_fx_fill(void);
extern unsigned edge_gifts,edge_badges,edge_full;
#define EDGE_U(name,x) do{uart_puts(" " name "=");uart_num((unsigned)(x));}while(0)
static unsigned edge_n,edge_success,edge_gap,edge_commit_gap,edge_call_us;
static unsigned edge_prev_call,edge_prev_commit,edge_save_us,edge_load_us;
static unsigned edge_started,edge_done,edge_pending,edge_resumed,edge_before,edge_after;
static unsigned edge_timer_seen,edge_last_timer,edge_wrap,edge_last_pressure;
static unsigned edge_pub,edge_snapshot_clock;
static unsigned edge_dma_pumps,edge_dma_writes,edge_preframe,edge_frame_gap;
static unsigned edge_voices_at_wrap,edge_postwrap_frames;
static int edge_wrapped;
static void edge_max(unsigned *m,unsigned v) { if(v>*m)*m=v; }
static void edge_guard(int init) {
    const unsigned spans[]={EDGE_BSS,0x3fec0u,0x3ff02u,0x3ffe0u,0x40000u,0x47fe0u};
    for(unsigned n=0;n<sizeof spans/sizeof spans[0];n++) {
        for(unsigned j=0;j<32;j++) {
            unsigned char *p=game.ewram+spans[n]+j;
            unsigned char marker=(unsigned char)(0xa5u^j);
            if(init)*p=marker;else if(*p!=marker)edge_errors++;
        }
    }
}
static void edge_pump(void) {
    unsigned t=clock_us(), old=audio_count();
    if(edge_n)edge_max(&edge_gap,t-edge_prev_call);
    edge_prev_call=t;edge_n++;
    if(edge_pending)edge_dma_pumps++;
    audio_pump();
    unsigned stop=clock_us();
    edge_max(&edge_call_us,stop-t);
    if(audio_count()!=old) {
        if(edge_success)edge_max(&edge_commit_gap,stop-edge_prev_commit);
        edge_prev_commit=stop;edge_success++;
        if(edge_pending)edge_dma_writes++;
    }
}
static void edge_report(void) {
    edge_guard(0);
    uart_puts("EDGE");
    EDGE_U("pumps",edge_n);EDGE_U("nonempty",edge_success);
    EDGE_U("max_call_gap_us",edge_gap);EDGE_U("max_write_batch_gap_us",edge_commit_gap);
    EDGE_U("max_pump_us",edge_call_us);EDGE_U("max_save_us",edge_save_us);EDGE_U("max_load_us",edge_load_us);
    EDGE_U("max_frame_gap_us",edge_frame_gap);EDGE_U("issued",edge_started);
    EDGE_U("completed",edge_done);EDGE_U("resumed",edge_resumed);
    EDGE_U("pre",edge_before);EDGE_U("post",edge_after);
    EDGE_U("wr",edge_wrap);EDGE_U("ticks",cartridge_ticks);
    EDGE_U("pubs",edge_count);EDGE_U("lastpub",edge_lastpub);
    EDGE_U("host",gba_read(&game,0x02000000u+offsetof(GameState,host_clock),4));
    EDGE_U("full",edge_full);EDGE_U("gifts",edge_gifts);EDGE_U("badges",edge_badges);
    EDGE_U("dma_pumps",edge_dma_pumps);EDGE_U("dma_nonempty",edge_dma_writes);
    EDGE_U("voices_at_wrap",edge_voices_at_wrap);EDGE_U("postwrap_frames",edge_postwrap_frames);
    EDGE_U("err",edge_errors);EDGE_U("at",clock_us());uart_puts("\n");
}
static void edge_arm_dma(void) {
    if(edge_pending || game.dma_remaining || gba_read(&game,0x02000000u,4)!=0x46454154u) {
        edge_errors++;return;
    }
    gba_write(&game,0x0203ff00u,0,2);
    gba_write(&game,0x040000d4u,0x02000000u,4);
    gba_write(&game,0x040000d8u,0x0203ff00u,4);
    gba_write(&game,0x040000dcu,0x81400000u,4);
    if(game.dma_remaining!=65536u)edge_errors++;
    gba_run(&game,2048);
    if(game.dma_remaining!=63488u || game.dma_dst!=0x0203ff00u ||
       game.dma_src!=0x02000000u || gba_read(&game,0x0203ff00u,2)!=0x4154u)edge_errors++;
    edge_pending=1;edge_started++;
    if(edge_wrapped)edge_after++;else edge_before++;
    edge_fx_fill();
}
static void edge_before_loop(void) {
    unsigned t=clock_us();
    if(edge_timer_seen && t<edge_last_timer) {
        edge_wrap++;edge_wrapped=1;
        edge_voices_at_wrap=edge_gifts+edge_badges;
    }
    edge_last_timer=t;edge_timer_seen=1;
    if(EDGE_AUTO && !edge_pending && !game.dma_remaining &&
       ((!edge_wrapped && t>=4190000000u) || (edge_wrapped && t<90000000u)) &&
       t-edge_last_pressure>=13000000u &&
       !gba_read(&game,0x02000000u+offsetof(GameState,render_busy),4) &&
       gba_read(&game,0x02000000u,4)==0x46454154u) {
        edge_arm_dma();edge_last_pressure=t;
    }
}
static void edge_finished(void) {
    if(edge_pending && !game.dma_remaining) {
        if(gba_read(&game,0x0203ff00u,2)!=0x4154u || (game.io[0xdf]&0x80u))edge_errors++;
        edge_guard(0);
        gba_write(&game,0x0203ff00u,0,2);
        edge_pending=0;edge_done++;
        if(!EDGE_AUTO)uart_puts("EDGE DMA COMPLETE\n");
    }
    if(frames!=edge_preframe) {
        unsigned now=clock_us();
        if(edge_preframe)edge_max(&edge_frame_gap,now-edge_pub);
        edge_pub=now;edge_preframe=frames;
        if(edge_wrapped)edge_postwrap_frames++;
    }
}
static void edge_store(void) {
    edge_arm_dma();
    edge_snapshot_clock=gba_read(&game,0x02000000u+offsetof(GameState,host_clock),4);
    unsigned t=clock_us();
    snapshot_save(&game);
    edge_max(&edge_save_us,clock_us()-t);
}
static int edge_fetch(void) {
    unsigned t=clock_us();
    int ok=snapshot_load(&game);
    edge_max(&edge_load_us,clock_us()-t);
    if(ok) {
        if(edge_pending || game.dma_remaining!=63488u || game.dma_dst!=0x0203ff00u ||
           game.dma_src!=0x02000000u ||
           gba_read(&game,0x02000000u+offsetof(GameState,host_clock),4)!=edge_snapshot_clock)
            edge_errors++;
        edge_pending=1;edge_resumed++;
    }
    return ok;
}
"""
EDGE_DRIVER = r"""
void edge_fx_fill(void) {
    for(unsigned i=1;i<=8;i++)audio_fx(0x7f000000u|(i<<8)|FX_PAGE);
    if(fx_queue_len==8)edge_full++;
    audio_fx(0x7f000900u|FX_GIFT);audio_fx(0x7f000a00u|FX_BADGE);
}
"""


def probe(root, tmp, info, auto):
    main = (root/'src/kernel/main.c').read_text()
    drv = (root/'src/kernel/drivers.c').read_text()
    drv = once(drv, 'static unsigned fx_seen,',
               'unsigned edge_gifts,edge_badges,edge_full;\nstatic unsigned fx_seen,')
    drv = once(drv, 'unsigned id=fx_queue[pick];',
               'unsigned id=fx_queue[pick];\n'
               '        if(edge_full && id==FX_GIFT)edge_gifts++;\n'
               '        if(edge_full && id==FX_BADGE)edge_badges++;') + EDGE_DRIVER
    main = once(main, 'static void publish_clock(void) {',
                'static unsigned edge_errors,edge_count,edge_lastpub;\nstatic void publish_clock(void) {')
    main = once(main, 'unsigned elapsed=(clock_us()-tick_epoch_us)/16667u;',
                'unsigned edge_now=clock_us();\n    unsigned elapsed=(edge_now-tick_epoch_us)/16667u;')
    main = once(main, '    cartridge_ticks+=elapsed;',
                '    cartridge_ticks+=elapsed;\n'
                '    edge_count++;edge_lastpub=edge_now;\n    if(edge_now-tick_epoch_us>=16667u)edge_errors++;')
    main = once(main, 'if(restored) resume_game();',
                'if(restored){resume_game();if(cartridge_ticks!=edge_snapshot_clock)edge_errors++;}')
    main = once(main, '        audio_pump();', '        edge_pump();')
    main = once(main, 'serve_save_request();audio_pump();', 'serve_save_request();edge_pump();')
    main = once(main, 'snapshot_save(&game);', 'edge_store();')
    main = once(main, 'int restored=snapshot_load(&game);', 'int restored=edge_fetch();')
    main = once(main, 'game_state_view=(uint32_t)game.ewram;',
                'game_state_view=(uint32_t)game.ewram;\n    edge_guard(1);')
    main = once(main, 'keyboard_poll(&input);', 'edge_before_loop();keyboard_poll(&input);')
    main = once(main, '        loops++;', '        loops++;edge_finished();')
    main = once(main, 'last=clock_us();status();', 'last=clock_us();status();edge_report();')
    main = once(main, 'void kernel_main(void) {', EDGE_MAIN + '\nvoid kernel_main(void) {')
    spec = ast.parse((root/'scripts/build.py').read_text())
    src = next(ast.literal_eval(i.value) for i in ast.walk(spec)
               if isinstance(i, ast.Assign) and getattr(i.targets[0], 'id', '') == 'src')
    for name, body in [('main.c',main),('drivers.c',drv)]:
        dst = tmp/name
        dst.write_text(body)
        src[src.index('src/kernel/'+name)] = str(dst)
    elf = tmp/'probe.elf'
    subprocess.run(['arm-none-eabi-gcc','-mcpu=arm926ej-s','-marm','-O2','-std=c99',
                    '-ffreestanding','-fno-builtin','-Wall','-Wextra','-Werror','-DGAME_RULES_KERNEL',
                    f'-DEDGE_AUTO={int(auto)}',f'-DEDGE_BSS={info["ewram_bss"]}',
                    '-Isrc/gba','-Isrc/kernel','-Ibuild','-Isrc/game','-nostdlib',
                    '-Wl,-z,noexecstack','-Wl,-T,src/kernel/link.ld',*src,'-lgcc','-o',elf],
                   cwd=root, check=True)
    return elf


def parse(log, keyword):
    rows = []
    for line in log.splitlines(keepends=True):
        if line.startswith(keyword+' ') and line.endswith('\n'):
            fields = line.rstrip().split()[1:]
            if all('=' in field for field in fields):
                rows.append({k:int(v) for k,v in (f.split('=',1) for f in fields)})
    return rows


def common(folder):
    log = (folder/'serial.log').read_text(errors='replace')
    check('SELFTEST failures=0\n' in log and 'READY ROM=524288\n' in log, log[-600:])
    check('FAULT code=' not in log and ' FAIL\n' not in log, log[-600:])
    stats, edges = parse(log,'STAT'), parse(log,'EDGE')
    save(folder/'measurements.json', dict(stats=stats, probe=edges))
    check(len(stats)>=3 and len(edges)>=3 and abs(len(stats)-len(edges))<=1,
          (len(stats),len(edges)))
    check(all(not r['err'] for r in edges), '边界标记或 DMA、时钟状态异常')
    check(all(not r['fault'] and r['playing'] for r in stats), '游戏或独立音乐异常')
    check(all(0 < ((b['us']-a['us']) & 0xffffffff) < 2000000 and b['audio']>a['audio']
              and b['loops']>a['loops'] for a,b in zip(stats,stats[1:])), '串口计数停顿')
    last = edges[-1]
    check(last['nonempty']>0 and last['pumps']==stats[len(edges)-1]['loops']*2,
          ('循环与补音调用次数不符',last, stats[len(edges)-1]))
    check(last['dma_pumps']>0 and last['full']==last['issued'] and
          last['issued']==last['gifts']==last['badges'], ('音效未全部进入声部',last))
    check(last['issued']+last['resumed']==last['completed'], ('DMA 未完成',last))
    check(stats[-1]['frames']>stats[0]['frames'] and not stats[-1]['kmask'], stats[-1])
    return log,stats,edges


def realtime(root, tmp, folder, elf):
    from qemu_session import Session
    from run import command
    from device_audit import ready, capture
    from qa.device import snap
    view = symbols(elf)['game_state_view'][0]
    def launch(**kw):
        args=command(**kw)
        args[args.index('-kernel')+1]=str(elf)
        return args
    def frame(s, name):
        s.until(lambda:not s.state()['render_busy'])
        time.sleep(.45)
        pixels=capture(s, name).crop((20,36,620,436))
        check(len(pixels.getcolors(100000) or [])>4, '画面颜色数量过少')
        return hashlib.sha256(pixels.tobytes()).hexdigest()
    images=[]
    with patch('qemu_session.command',launch), Session(folder) as s:
        ready(s)
        p=tmp/'view.bin'
        s.qmp('pmemsave',val=view,size=4,filename=str(p))
        s.state_address=struct.unpack('<I',p.read_bytes())[0]
        check(s.state_address and s.state()['magic']==0x46454154,'探针符号或游戏状态地址无效')
        s.tap_to_phase('ret',7)
        s.tap_to_phase('tab',3)
        base_frame=frame(s,'before')
        start=s.audio_time()
        for i in (1,2):
            saved=s.state()
            snap(s)
            s.until(lambda:s.log().count('EDGE DMA COMPLETE')==2*i-1)
            s.until(lambda:(lambda q: q and q[-1]['gifts']==i and q[-1]['badges']==i)
                    (parse(s.log(),'EDGE')))
            s.press('right')
            s.until(lambda:s.state()['atlas_page']!=saved['atlas_page'])
            changed=frame(s,f'moved-{i}')
            check(changed!=base_frame,'右键未改变图鉴画面')
            snap(s,True)
            s.until(lambda:s.log().count('EDGE DMA COMPLETE')==2*i)
            restored=frame(s,f'restored-{i}')
            st=s.state()
            images.append(dict(before=base_frame,moved=changed,restored=restored))
            check(st['phase']==3 and st['atlas_page']==saved['atlas_page'] and restored==base_frame,
                  ('F9 图鉴不一致',images))
        s.until(lambda:(lambda q: q and q[-1]['completed']==4)(parse(s.log(),'EDGE')))
        s.until(lambda:not any(s.stats().get(k,1) for k in ('kmask','iq','kq')))
        end=s.audio_time()
    log,stats,edges=common(folder)
    e=edges[-1]
    check(log.count('EVENT SNAPSHOT SAVED')==log.count('EVENT SNAPSHOT RESTORED')==2,
          '快照事件次数错误')
    check((e['issued'],e['resumed'],e['completed'])==(2,2,4),e)
    levels=[]
    with wave.open(str(folder/'audio.wav'),'rb') as w:
        check((w.getnchannels(),w.getframerate(),w.getsampwidth())==(2,44100,2),w.getparams())
        w.setpos(math.ceil(start*44100))
        for _ in range(int((end-start)*5)):
            block=array.array('h',w.readframes(8820))
            check(len(block)==17640,'录音不满一个检查窗口')
            levels.append(round(math.sqrt(sum(v*v for v in block)/len(block)),3))
    check(levels and min(levels)>0,levels)
    return dict(cycles=2,images=images,rms_200ms=levels,min_rms=min(levels),
                last=stats[-1],probe=e,remaining_per_snapshot=63488)


def check_publications(edges):
    # The ROM clears BSS before exposing its magic. No tick exists until then.
    n=prev=counter=last=0
    for i,r in enumerate(edges):
        count=r['pubs']
        if not count:
            check(not n and not r['ticks'] and not r['host'] and not r['lastpub'],
                  ('未发布时钟状态异常',i,r))
            continue
        delta=(r['lastpub']-prev)&0xffffffff
        check(count>n and r['ticks']>last and (not n or 0<delta<2000000),
              ('发布时钟停滞或跳回',i,r))
        counter+=delta
        check(r['host']==r['ticks']==counter//16667,('卡带时钟与发布时刻不符',i,r,counter))
        if not n:first=i
        n,prev,last=count,r['lastpub'],r['ticks']
    check(n and len(edges)-first>=3 and counter>=1<<32,'未跨过完整的发布时钟周期')
    return dict(initializing=first,checked=len(edges)-first,publications=n,last_us=counter)


def wrap(root,tmp,folder,elf):
    from run import command
    cmd=command(audio='none',display='none',mem_path=str(tmp/'accelerated.ram'),
                extra=['-icount','shift=8,sleep=off'])
    cmd[cmd.index('-kernel')+1]=str(elf)
    path=folder/'serial.log'
    t0=time.monotonic()
    with (folder/'qemu.log').open('w') as err, subprocess.Popen(
          cmd+['-serial','file:'+str(path)],cwd=root,stdout=err,stderr=subprocess.STDOUT) as proc:
        try:
            position=0
            carry=''
            seen=0
            while True:
                check(proc.poll() is None,'QEMU 提前退出')
                check(time.monotonic()-t0<900,'跨回绕测试超时')
                if path.exists():
                    with path.open('rb') as f:
                        f.seek(position);part=f.read();position=f.tell()
                    carry+=part.decode('ascii','replace')
                    upto=carry.rfind('\n')+1
                    block,carry=carry[:upto],carry[upto:]
                    check('FAULT code=' not in block,'内核上报故障')
                    rows=parse(block,'EDGE')
                    if rows:
                        row=rows[-1]
                        check(not row['err'],('边界保护失败',row))
                        if row['wr'] and row['at']>165000000 and row['at']<1000000000:
                            break
                        if row['at']//500000000>seen:
                            seen=row['at']//500000000
                            print('SP804 进度',row['at'],'微秒',flush=True)
                time.sleep(.2)
        finally:
            if proc.poll() is None:proc.terminate()
            proc.wait(timeout=12)
    log,stats,edges=common(folder)
    crossings=[i for i in range(1,len(stats)) if stats[i]['us']<stats[i-1]['us']]
    check(len(crossings)==1,crossings)
    i=crossings[0]
    e=edges[-1]
    check(e['wr']==1 and e['pre']>=2 and e['post']>=2 and not e['resumed'], e)
    check(0<e['voices_at_wrap']<e['gifts']+e['badges'] and e['postwrap_frames']>0,e)
    check(stats[i-1]['frames']>stats[0]['frames'] and stats[-1]['frames']>stats[i]['frames'],
          '计时器回绕前后没有持续提交画面')
    timing=check_publications(edges)
    dt=sum((b['us']-a['us']) & 0xffffffff for a,b in zip(stats,stats[1:]))
    return dict(publications=timing,virtual_seconds=round(dt/1e6,3),wall_seconds=round(time.monotonic()-t0,3),
                reports=len(stats),before=stats[i-1],after=stats[i],last=stats[-1],probe=e)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--root',type=Path,default=Path.cwd())
    ap.add_argument('--out',type=Path,required=True)
    ap.add_argument('--mode',choices=['both','realtime','wrap'],default='both')
    a=ap.parse_args()
    root=a.root.resolve();out=a.out.resolve()
    sys.dont_write_bytecode=True
    sys.path.insert(0,str(root/'scripts'))
    from build_stamp import current,artifacts
    from run import ROOT
    check(__debug__ and root==ROOT and current(root),'请先完整构建独立副本，不要关闭断言')
    check(not out.is_relative_to(root),'证据目录需位于工程外')
    out.mkdir(parents=True,exist_ok=False)
    data={'root':str(root),'layout':layout(root),'build':artifacts(root),
          'qemu':subprocess.check_output(['qemu-system-arm','--version'],text=True).splitlines()[0],
          'script':sha(Path(__file__)),'checks':{}}
    print(data,flush=True)
    ok=True
    for name,fn in [('realtime',realtime),('wrap',wrap)]:
        if a.mode not in (name,'both'):continue
        dest=out/name;dest.mkdir()
        row=data['checks'][name]={'status':'FAIL'}
        try:
            with tempfile.TemporaryDirectory(prefix='feather-edge-') as d:
                tmp=Path(d)
                elf=probe(root,tmp,data['layout'],name=='wrap')
                row['kernel_sha256']=sha(elf)
                row.update(fn(root,tmp,dest,elf))
                row['status']='PASS'
        except Exception:
            ok=False
            (dest/'error.txt').write_text(traceback.format_exc(),encoding='utf8')
            traceback.print_exc()
        save(out/'summary.json',data)
        print(name,row['status'],row.get('probe',''),flush=True)
    data['build_unchanged']=current(root) and artifacts(root)==data['build']
    ok=ok and data['build_unchanged']
    data['status']='PASS' if ok else 'FAIL'
    save(out/'summary.json',data)
    return 0 if ok else 1


if __name__=='__main__':
    raise SystemExit(main())
