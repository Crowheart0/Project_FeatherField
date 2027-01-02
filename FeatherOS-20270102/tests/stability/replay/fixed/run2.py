#!/usr/bin/python3
"""在正式工程根目录运行
/usr/bin/python3 -B tests/stability/phase/save_phase.py --out 工程外新目录 [--case T02|T05]

仅用临时盘和按键改变进度。读断点使用本机 QEMU 提供的硬件断点、写监视点，
不改寄存器、指令或客体数据。脚本不会保留测试盘及原始音视频。
"""
import argparse
from contextlib import contextmanager
import hashlib
import json
from pathlib import Path
import re
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import traceback

ROOT = Path.cwd().resolve()
sys.path.insert(0, str(ROOT/'scripts'/'qa'))
import rollback as rb
import bank_guard as bg
from qa.device import snap
from rollback import (Session, check, read, sha, word, fnv, current, artifacts,
                      V2, V3, STRIDE, BACK, VM, RECORD, MAGIC, ACTIVE,
                      menu, done, fixture, ready, capture, fresh_stats, choose,
                      overwrite, title_load)
from bank_guard import wait_screen, flags

SLOT = 3
PRIMARY = V3 + SLOT*STRIDE
UNDO = BACK + SLOT*STRIDE
OFFICIAL = 'e09e03707fa5af4ae3179d28f46d24bcab80f28e58dba071510d6348c7d7b70c'
ROM = 'db4570b8bf589cf9702086cbbb731566bd80c8cb7e63dc5c76a9e00b9f7989a9'
EVENT = dict(f5='EVENT SNAPSHOT SAVED', f9='EVENT SNAPSHOT RESTORED')
CODES = dict(f5=0x03, f9=0x01)
# Only this official ARM image is accepted. Check the code words before using PCs.
PCS = {
    'start':       (0x14610, None),
    'copy-start':  (0x14740, 'ebfff844'),
    'invalidate':  (0x13810, 'e7803985'),
    'precommit':   (0x138c8, 'e7843985'),
    'published':   (0x138cc, 'e8bd81f0'),
    'retire':      (0x14698, 'e5883000'),
    'retired':     (0x1469c, 'e8bd87f0'),
}
WATCH = {'backup-mid': UNDO+0x40000, 'primary-mid': PRIMARY+0x40000}
STAGES = {
    'start': 'invalidate',
    'backup-mid': 'invalidate',
    'primary-mid': 'precommit',
    'precommit': 'published',
    'published': 'retire',
}

def dump(path, obj):
    path.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf8')

def verify_elf():
    asm=subprocess.check_output(['arm-none-eabi-objdump','-d','build/kernel.elf'],text=True)
    check('00014610 <save_slot_write>:' in asm and '000137c8 <save_bank_write>:' in asm,'保存函数地址改变')
    words={int(pc,16):op for pc,op in re.findall(r'^\s*([0-9a-f]+):\s+([0-9a-f]{8})\s',asm,re.M)}
    for name,(pc,op) in PCS.items():
        check(pc in words and (op is None or words[pc]==op),('正式构建指令不符',name))
    return {name:f'{pc:#x} {words[pc]}' for name,(pc,_) in PCS.items()}

def events(s):
    return [line for line in s.log().splitlines() if line.startswith('EVENT ')]

def fields(s):
    state=s.state()
    return {k:state[k] for k in ('phase','menu_screen','menu_row','save_request','save_result',
                                 'quit_after_save','record_count','habitat','score','seen')}

def hashes(banks):
    return {name:sha(value) for name,value in banks.items()}

def verify_other(old,new):
    check(old.keys()==new.keys(),'盘分区异常')
    changed=[k for k in old if old[k]!=new[k]]
    check(set(changed)<={'slot4','undo4'},('非目标槽有写入',changed))
    check(old['slot4'][RECORD:]==new['slot4'][RECORD:] and
          old['undo4'][16+RECORD:]==new['undo4'][16+RECORD:],'主槽或回滚区填充被改写')
    return changed

def valid_new(record,old,magic):
    check(word(record)==magic and record[4:16]==old[4:16] and
          word(record,16)==fnv(record[20:RECORD]),'新档版本、长度、ROM、校验或标记错误')
    check(word(record,20+112+8)==1 and word(record,20+112+32)==0,'未保存新生境或清空旧图鉴')

def valid_backup(undo,old,active):
    check(word(undo)==active and word(undo,8)==SLOT and word(undo,12)==word(old,12)
          and undo[16:16+RECORD]==old[:RECORD]
          and word(undo,4)==fnv(undo[8:16+RECORD]),'回滚事务字段或旧记录有误')

def verify_final(path,old):
    now=bg.banks(path)
    # After F8 the retired backup may already contain the same previous record.
    check('slot4' in verify_other(old,now),'本次写入缺失')
    valid_new(now['slot4'],old['slot4'],MAGIC)
    valid_backup(now['undo4'],old['slot4'],0)
    return now

def screen(s,name):
    time.sleep(.22)
    pic=capture(s,name)
    return sha(pic.crop((20,36,620,436)).tobytes())

@contextmanager
def session(out,disk,debug=False):
    # Keep only public UART lines, PS/2 bytes, key events and selected PNGs.
    out.mkdir(parents=True,exist_ok=False)
    with tempfile.TemporaryDirectory(prefix='ff-p-') as temp:
        folder=Path(temp)
        trace=folder/'events'
        trace.write_text('ps2_put_keycode\nqmp_enter_send_key\nqmp_exit_send_key\n')
        path=folder/'gdb'
        extra=['-trace',f'events={trace}']
        if debug:extra.extend(['-gdb',f'unix:{path},server=on,wait=off','-d','int'])
        try:
            with Session(folder,disk,extra=extra) as s:
                s.debug_path=path
                yield s
        finally:
            for p in folder.iterdir():
                if p.suffix=='.png' or p.name in ('events.json','serial.log'):
                    shutil.copyfile(p,out/p.name)
            if (folder/'qemu.log').exists():
                stripped=re.sub(r'ps2_put_keycode 0x[0-9a-f]+ keycode ','PS2 ',
                                 (folder/'qemu.log').read_text(errors='replace'))
                (out/'ps2.log').write_text('\n'.join(line for line in stripped.splitlines()
                                           if line.startswith(('PS2 ','qmp_')))+'\n')
                unexpected=[line for line in stripped.splitlines()
                            if not line.startswith(('PS2 ','qmp_'))]
                if unexpected:(out/'diagnostic.log').write_text('\n'.join(unexpected)+'\n')
        log=(out/'serial.log').read_text(errors='replace')
        check(log.count('BOOT FeatherOS ARM926')==1 and log.count('SELFTEST failures=0\n')==1 and
              'FAULT code=' not in log and
              not re.search(r'fault=[1-9]',log),'启动自检或虚拟机故障')

def seed(path,folder,row):
    fixture(path)
    with session(folder,path) as s:
        ready(s)
        s.start_field()
        s.observe()
        s.until(lambda:s.state()['phase']==1)
        check(s.state()['seen']==1 and s.state()['score']==6,'初始记录应有一张 6 分照片')
        for i in range(4):
            menu(s,1)
            choose(s,i)
            occupied=flags(s)[i]
            s.press('a')
            if occupied:
                wait_screen(s,10)
                s.press('ret')
            done(s)
            s.tap_to_phase('a',1)
        row['slots']=flags(s)
        check(row['slots']==[0x80610001]*4,row['slots'])
    orig=bg.banks(path)
    check(word(orig['v2'])==MAGIC and len(set(sha(orig[f'slot{i}']) for i in range(1,5)))==4,
          '需要非空旧区及四个可区分的主槽')
    row['banks']=hashes(orig)

def command(sock,body):
    """Only GDB hardware breakpoints and write watchpoints, no target writes."""
    check(re.fullmatch('[Zz][12],[0-9a-f]+,[14]',body),body)
    packet=body.encode()
    sock.sendall(b'$'+packet+b'#'+f'{sum(packet)%256:02x}'.encode())
    def char():
        part=sock.recv(1)
        if not part:raise EOFError('调试端断开')
        return part
    check(char()==b'+' and char()==b'$','断点请求未确认')
    data=b''
    for _ in range(100):
        ch=char()
        if ch==b'#':break
        data+=ch
    check(int(char()+char(),16)==sum(data)%256,'调试应答校验失败')
    sock.sendall(b'+')
    check(data==b'OK',('QEMU 不支持所需断点',data))

def pc(s):
    state=s.qmp('query-status')
    check(not state['running'] and state['status']=='debug',state)
    registers=s.qmp('human-monitor-command',**{'command-line':'info registers'})
    return int(re.search(r'R15=([0-9a-fA-F]+)',registers)[1],16)

def arm(sock,phase,on=True):
    prefix='Z' if on else 'z'
    spec=f'2,{WATCH[phase]:x},1' if phase in WATCH else f'1,{PCS[phase][0]:x},4'
    command(sock,prefix+spec)

def await_stop(s,stage):
    s.until(lambda:not s.qmp('query-status')['running'],timeout=12)
    addr=pc(s)
    if stage in WATCH:check(addr in (0x12870,0x12874),('未停在逐字节拷贝处',hex(addr)))
    else:check(addr==PCS[stage][0],('停止位置不符',hex(addr),stage))
    return addr

def stop_enter(s,sock,stage,delayed=False):
    s.qmp('stop')
    sock.connect(str(s.debug_path))
    sock.settimeout(4)
    arm(sock,stage)
    if stage in WATCH:
        sock.sendall(b'$c#63')
        check(sock.recv(1)==b'+','GDB 继续命令未确认')
    else:s.qmp('cont')
    if delayed:s.key('ret',1500)
    else:s.set_keys({'ret'},True)
    if stage in WATCH:
        check(sock.recv(1)==b'$','缺少 GDB 停止应答')
        body=b''
        while len(body)<512:
            part=sock.recv(1)
            check(part,'调试连接已断开')
            if part==b'#':break
            body+=part
        else:raise ValueError('停止应答过长')
        check(int(sock.recv(1)+sock.recv(1),16)==sum(body)%256,'停止应答校验失败')
        sock.sendall(b'+')
        reply=body.decode('ascii')
        match=re.search(r'watch:([0-9a-fA-F]+);',reply)
        check(reply.startswith('T05') and match and int(match[1],16)==WATCH[stage],
              ('命中位置不符',stage,reply))
        s.events.append(dict(t=round(time.monotonic()-s.started,3),gdb_reply=reply))
    return await_stop(s,stage)

def inspect(s,path,phase,old):
    observed=bg.banks(path)
    changed=verify_other(old,observed)
    a,b=observed['slot4'],observed['undo4']
    prev=old['slot4']
    if phase in ('start','copy-start','backup-mid','invalidate'):
        check(a==prev,'旧槽提前失效')
    if phase in ('start','copy-start','backup-mid'):
        check(word(b)==0,'备份未完成即发布')
        if phase=='start':check(not changed,'事务开始前已改盘')
        if phase=='backup-mid':
            check(b[16:0x40000]==prev[:0x40000-16] and
                  b[0x40001:]==old['undo4'][0x40001:],'备份未停在复制中途')
    else:
        valid_backup(b,prev,0 if phase=='retired' else ACTIVE)
    if phase=='primary-mid':
        check(word(a)==0 and word(a,20+112+8)==1 and a[0x40001:]==prev[0x40001:],
              '主槽未停在复制中途')
    if phase in ('precommit','published','retire','retired'):
        valid_new(a,prev,0 if phase=='precommit' else MAGIC)
    check(fields(s)['save_request']==0x103,'未处于第四槽写入请求')
    return dict(phase=phase,pc=hex(pc(s)),watch=hex(WATCH[phase]) if phase in WATCH else None,
                magic=hex(word(a)),undo=hex(word(b)),changed=changed,slot_sha256=sha(a),
                undo_sha256=sha(b),events=events(s))

def cut(path,out,stage,row):
    old=bg.banks(path)
    with socket.socket(socket.AF_UNIX) as sock,session(out,path,True) as s:
        overwrite(s,SLOT)
        stop_enter(s,sock,stage)
        row['power_cut']=inspect(s,path,stage,old)
    check(sha(bg.banks(path)['slot4'])==row['power_cut']['slot_sha256'],'停机后主槽变化')

def reload_commit(path,folder,expected):
    with session(folder,path) as s:
        title_load(s)
        check(not any('ROLLBACK' in e for e in events(s)),'已提交新档不应回滚')
        choose(s,SLOT)
        check(flags(s)==[0x80610001]*3+[0x80010000],flags(s))
        s.key('f8',80)
        time.sleep(.28)
        check(not any('ROLLBACK' in e for e in events(s)),'已发布记录被 F8 反转')
        s.press('a')
        done(s)
        s.tap_to_phase('a',1)
        state=fields(s)
        check(state['score']==0 and state['habitat']==1 and state['seen']==0 and
              state['record_count']==0 and not fresh_stats(s)['fault'],'冷读未恢复新进度')
    check(bg.banks(path)==expected,'冷重启修改了数据')
    return state

def t02(path,out,row):
    old=bg.banks(path)
    cut(path,out/'cut','primary-mid',row)
    torn=bg.banks(path)
    with session(out/'restore',path) as s:
        overwrite(s,SLOT)
        check(flags(s)==[0x80610001]*3+[3],flags(s))
        wait_screen(s,10)
        row['expired']=fields(s)
        screen(s,'stale-confirm')
        snap(s)
        time.sleep(.25)
        s.press('b')
        wait_screen(s,1)
        s.press('b')
        wait_screen(s,0)
        s.tap_to_phase('b',1)
        menu(s,2)
        choose(s,SLOT)
        wait_screen(s,2)
        check(bg.banks(path)==torn and flags(s)[SLOT]==3,'F8 前持久区变化')
        screen(s,'damaged')
        s.key('f8',80)
        s.until(lambda:'EVENT ROLLBACK SLOT 4' in s.log())
        wait_screen(s,2)
        fixed=bg.banks(path)
        check(verify_other(torn,fixed) and fixed['slot4']==old['slot4'] and
              word(fixed['undo4'])==0 and fixed['undo4'][4:]==torn['undo4'][4:],'F8 恢复未逐字节还原')
        check(flags(s)==[0x80610001]*4,flags(s))
        row['recovered']=hashes(fixed)
        screen(s,'recovered')
        s.press('b')
        wait_screen(s,0)
        s.tap_to_phase('b',1)
        menu(s,1)
        choose(s,SLOT)
        wait_screen(s,1)
        row['fresh_screen']=screen(s,'fresh-list')
        row['after_f9']=bg.restore(s,1,SLOT)
        row['f9_screen']=screen(s,'restored-list')
        check(row['fresh_screen']==row['f9_screen'] and row['after_f9']==[0x80610001]*4,
              'F9 界面或摘要未刷新')
        s.press('ret')
        wait_screen(s,1)
        check(bg.banks(path)==fixed,'旧确认 Enter 意外生效')
        for k in (1,2):
            s.press('a')
            wait_screen(s,10)
            check(bg.banks(path)==fixed,('A 直接覆盖',k))
        screen(s,'new-confirm')
        s.press('b')
        wait_screen(s,1)
        check(bg.banks(path)==fixed,'取消确认意外写盘')
        s.press('a')
        wait_screen(s,10)
        s.press('ret')
        done(s)
        row['events']=events(s)
        check(row['events']==['EVENT ROLLBACK AVAILABLE 8',EVENT['f5'],'EVENT ROLLBACK SLOT 4',
                              EVENT['f9']],row['events'])
    final=verify_final(path,fixed)
    row['final']=hashes(final)
    row['cold']=reload_commit(path,out/'cold',final)

def publication_cut(path,out,row,stage):
    old=bg.banks(path)
    cut(path,out/'cut',stage,row)
    before=bg.banks(path)
    if stage=='precommit':
        with session(out/'restart',path) as s:
            rb.recover(s,SLOT,0)
            check(flags(s)==[0x80610001]*4,flags(s))
            row['events']=events(s)
        after=bg.banks(path)
        check(verify_other(before,after) and word(after['undo4'])==0 and
              after['undo4'][4:]==before['undo4'][4:] and
              after['slot4']==old['slot4'],'发布前 F8 未恢复完整旧档')
    else:
        expected=dict(before)
        expected['undo4']=bytes(4)+before['undo4'][4:]
        row['cold']=reload_commit(path,out/'restart',expected)
        after=verify_final(path,old)
    row['after']=hashes(after)

def ps2(s):
    raw=(s.runtime/'qemu.log').read_text(errors='replace')
    return [int(v,16) for v in re.findall(r'ps2_put_keycode .*? keycode (0x[0-9a-fA-F]+)',raw)]

def live_keys(s,keys):
    # No simulation of the game state. Queue two QMP commands together
    # to keep the guest inside the watched interval, then verify PS/2.
    packets=[dict(execute='cont'),dict(execute='input-send-event',arguments=dict(events=[
        dict(type='key',data=dict(down=True,key=dict(type='qcode',data=k))) for k in keys]))]
    s.events.append(dict(t=round(time.monotonic()-s.started,3),keys=list(keys),down=True))
    s.stream.write(b''.join(json.dumps(p).encode()+b'\r\n' for p in packets))
    for _ in packets:
        ret=s._read()
        check(ret.get('return')=={},('QMP 未在写入区间接收热键',ret))

def hotkeys(path,out,row,stage,order):
    old=bg.banks(path)
    delayed=stage=='precommit'
    row.update(keys=list(order),mode='queued-at-store' if delayed else 'live')
    guard=STAGES[stage]
    with socket.socket(socket.AF_UNIX) as sock,session(out/'keys',path,True) as s:
        overwrite(s,SLOT)
        wait_screen(s,10)
        snap(s)
        time.sleep(.27)
        stop_enter(s,sock,stage,delayed)
        row['entry']=inspect(s,path,stage,old)
        check(events(s)==[EVENT['f5']],'缺少确认页快照')
        before=len(ps2(s))
        check(before>0,'未记录 PS/2 键码')
        arm(sock,stage,False)
        arm(sock,guard)
        if delayed:
            # QMP input-send-event is rejected while stopped. send-key can
            # enqueue behind the timed Enter release, but PS/2 may receive it
            # only after the transaction. Keep this observation separate.
            s.events.append(dict(t=round(time.monotonic()-s.started,3),keys=list(order),queued=True))
            s.qmp('send-key',keys=[{'type':'qcode','data':k} for k in order],**{'hold-time':90})
            check(pc(s)==PCS['precommit'][0] and not word(read(path,PRIMARY,4)),'排队时提交点移动')
            s.qmp('cont')
        else:live_keys(s,order)
        await_stop(s,guard)
        row['guard']=inspect(s,path,guard,old)
        row['ps2_guard']=ps2(s)[before:]
        if not delayed:
            check(row['ps2_guard']==[CODES[k] for k in order],
                  ('区间结束前 PS/2 未收到两个按键',row['ps2_guard']))
        check(events(s)==[EVENT['f5']],'写入过程错误重入快照服务')
        arm(sock,guard,False)
        arm(sock,'retired')
        s.qmp('cont')
        await_stop(s,'retired')
        row['clean']=inspect(s,path,'retired',old)
        row['ps2_retired']=ps2(s)[before:]
        check(events(s)==[EVENT['f5']],'回滚标记尚未退休时已处理热键')
        final=verify_final(path,old)
        row['final']=hashes(final)
        arm(sock,'retired',False)
        # Even an identical second write would hit the header watchpoint.
        command(sock,f'Z2,{PRIMARY:x},1')
        s.qmp('cont')
        expected=[EVENT['f5']]+[EVENT[k] for k in order]
        s.until(lambda:len(events(s))>=3,timeout=7)
        if not delayed:s.set_keys(set(order)|{'ret'},False)
        s.until(lambda:not any(s.stats().get(k,1) for k in ('kmask','iq','kq')))
        time.sleep(.3)
        row['events']=events(s)
        check(row['events']==expected,('串口事件次序错误',row['events']))
        codes=ps2(s)[before:]
        row['ps2_final']=codes
        check(any(codes[i:i+2]==[CODES[k] for k in order] for i in range(len(codes)-1)),
              '未观察到相邻的真实热键码')
        state=fields(s)
        row['settled']=state
        check(state['phase']==13 and state['menu_screen'] in (0,1) and not state['save_request']
              and not state['save_result'] and not state['quit_after_save'],('恢复遗留授权或错误',state))
        if order[0]=='f9':
            check(state['menu_screen']==1 and state['menu_row']==SLOT,'F9 未丢弃旧确认页')
        if state['menu_screen']==0:
            check(state['menu_row']==0,'恢复到错误的暂停菜单项目')
            s.press('down')
            s.press('a')
        wait_screen(s,1)
        choose(s,SLOT)
        check(flags(s)==[0x80610001]*3+[0x80010000],('恢复列表过期',flags(s)))
        row['list']=flags(s)
        s.press('ret')
        wait_screen(s,1)
        s.press('a')
        wait_screen(s,10)
        screen(s,'fresh-confirm')
        s.press('b')
        wait_screen(s,1)
        check(s.qmp('query-status')['running'] and events(s)==expected and not fresh_stats(s)['fault'],
              '重复触发、故障或重放写入')
        check(bg.banks(path)==final,'热键后持久区变化')
        # QEMU's system GDB stub processes breakpoint changes while halted.
        s.qmp('stop')
        check(s.qmp('query-status')['status']=='paused','卸除监视点前未进入正常停机状态')
        command(sock,f'z2,{PRIMARY:x},1')
    check(bg.banks(path)==final,'退出后持久区变化')

def tasks():
    yield 'T02',t02,()
    for stage in ('precommit','published'):
        yield 'T05-cut-'+stage,publication_cut,(stage,)
    for stage in STAGES:
        for order in (('f5','f9'),('f9','f5')):
            yield 'T05-'+stage+'-'+'-'.join(order),hotkeys,(stage,order)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--case',choices=['T05']+[k for k,_,_ in tasks()])
    args=parser.parse_args()
    check(__debug__ and ROOT==rb.BUILD_ROOT and current(ROOT),'请在正式构建根目录启用断言')
    build=artifacts(ROOT)
    check(build['kernel.elf']==OFFICIAL and build['feather.gba']==ROM,'正式镜像摘要不匹配，禁止沿用旧断点')
    out=args.out.resolve()
    check(not out.is_relative_to(ROOT),'请把结果放在工程外的新目录')
    out.mkdir(parents=True,exist_ok=False)
    data=dict(script=sha(Path(__file__).read_bytes()),build=build,
              qemu=subprocess.check_output(['qemu-system-arm','--version'],text=True).splitlines()[0],
              pcs=verify_elf(),seed={},cases={})
    with tempfile.TemporaryDirectory(prefix='ff-p-') as td:
        src=Path(td)/'seed.ram'
        seed(src,out/'seed',data['seed'])
        dump(out/'summary.json',data)
        for name,fn,params in tasks():
            if args.case and args.case not in (name,name[:3]):continue
            row=data['cases'][name]=dict(status='FAIL')
            try:
                with tempfile.TemporaryDirectory(prefix='ff-p-') as tmp:
                    path=Path(tmp)/'trial.ram'
                    shutil.copyfile(src,path)
                    fn(path,out/name,row,*params)
                    check(hashes(bg.banks(src))==data['seed']['banks'],'基准盘已改变')
                    row['status']='PASS'
            except Exception:
                row['error']=traceback.format_exc()
                traceback.print_exc()
            dump(out/'summary.json',data)
            print(name,row['status'],flush=True)
    ok=bool(data['cases']) and all(item['status']=='PASS' for item in data['cases'].values())
    data['unchanged']=current(ROOT) and artifacts(ROOT)==build
    data['status']='PASS' if ok and data['unchanged'] else 'FAIL'
    dump(out/'summary.json',data)
    return int(data['status']!='PASS')

if __name__=='__main__':raise SystemExit(main())
