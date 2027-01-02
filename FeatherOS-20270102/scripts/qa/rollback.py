#!/usr/bin/python3
"""ARM QEMU 断电恢复专项。在已构建的工程根目录执行
python3 -B scripts/qa/rollback.py --out 工程外新目录 [--case retry]。
真实按键操作临时盘，写监视点只暂停 QEMU，不注入代码或改运行中内存。
"""
import argparse
from contextlib import closing
import hashlib
import json
from pathlib import Path
import socket
import struct
import subprocess
import sys
import tempfile
import time
import traceback

ROOT=Path.cwd().resolve()
sys.path.insert(0,str(ROOT/'scripts'))
from build_stamp import current,artifacts
from device_audit import ready,capture,fresh_stats
from fieldbook_cases import menu,done
from qemu_session import Session
from recovery_cases import watch_write
from run import ROOT as BUILD_ROOT
from upgrade_cases import (V2,V3,STRIDE,MAGIC,fixture,previous_disk,title_load,import_slot)

BACK=0x01200000
ACTIVE=0x554e4431
VM=0x78470
RECORD=20+VM
CASES={
    'retry':'覆盖中断后保留 DAMAGED，F8 恢复再中断仍可重试，重启读到前次完整进度。',
    'publish':'备份写到一半仍可读旧槽，正常新提交不能被 F8 反转，事后损坏不得冒充断电。',
    'legacy':'旧 v3、v2 在新覆盖中断后仍可恢复并按原规则导入，原始旧区不变。',
    'guards':'无效事务、错槽、版本、ROM、校验、地址及已提交主槽均拒绝回滚。',
}

def check(ok,detail):
    if not ok: raise AssertionError(detail)

def word(b,offset=0):
    return struct.unpack_from('<I',b,offset)[0]

def put(b,offset,v):
    struct.pack_into('<I',b,offset,v)

def sha(b):
    return hashlib.sha256(b).hexdigest()

def fnv(data):
    h=2166136261
    for b in data:h=((h^b)*16777619)&0xffffffff
    return h

def read(path,address,n=STRIDE):
    with path.open('rb') as f:
        f.seek(address)
        data=f.read(n)
    check(len(data)==n,'临时盘被截断')
    return data

def bank(path):
    return [read(path,V3+i*STRIDE) for i in range(4)]

def choose(s,slot):
    for _ in range(4):
        if s.state()['menu_row']==slot:return
        s.press('down')
    raise AssertionError('未选中指定槽')

def overwrite(s,slot):
    ready(s)
    s.start_field()
    s.press('right')
    check(s.state()['habitat']==1,'新进度未改变生境')
    menu(s,1)
    choose(s,slot)
    s.press('a')
    s.until(lambda:s.state()['menu_screen']==10)

def interrupt(path,folder,address,key,prepare):
    debug=path.parent/(folder.name+'.sock')
    with closing(socket.socket(socket.AF_UNIX)) as probe:
        with Session(folder,path,extra=['-gdb',f'unix:{debug},server=on,wait=off']) as s:
            prepare(s)
            s.qmp('stop')
            probe.connect(str(debug))
            watch_write(probe,address)
            s.qmp('cont')
            s.key(key,90)
            s.until(lambda:not s.qmp('query-status')['running'],timeout=12)
            reason=s.qmp('query-status')['status']
            check(reason=='debug',('未停在目标写入',reason))
    return dict(address=hex(address),stop=reason)

def load_broken(s,slot):
    title_load(s)
    check(f'EVENT ROLLBACK AVAILABLE {1<<slot}\n' in s.log(),'没有正确的待恢复槽')
    choose(s,slot)
    check(s.state()[f'save_slots_{slot}']==3,'半写记录必须继续报损坏')

def recover(s,slot,kind):
    load_broken(s,slot)
    time.sleep(.25)
    strip=capture(s,'pending').crop((20,462,620,471))
    check(len(set(strip.getdata()))>1,'缺少 F8 恢复提示')
    s.key('f8',90)
    s.until(lambda:f'EVENT ROLLBACK SLOT {slot+1}\n' in s.log(),timeout=8)
    s.until(lambda:s.state()['menu_screen']==2 and not s.state()['save_request'])
    state=s.state()
    summary=state[f'save_slots_{slot}']
    check((summary>>31 if kind==0 else summary==kind) and not state['save_result'],
          ('恢复后列表未正确刷新',summary))
    time.sleep(.25)
    strip=capture(s,'recovered').crop((20,462,620,471))
    check(len(set(strip.getdata()))==1,'已恢复但旧提示仍在')
    check(not fresh_stats(s)['fault'],'发生内核故障')
    return summary

def retry(path,folder,row):
    with Session(folder/'seed',path) as s:
        ready(s)
        s.start_field()
        for slot in (0,1):
            menu(s,1)
            choose(s,slot)
            s.press('a')
            done(s)
            s.tap_to_phase('a',1)
    before=bank(path)
    check(all(word(b)==MAGIC for b in before[:2]),'初始两槽无效')
    address=V3+STRIDE+0x40000
    row['primary_stop']=interrupt(path,folder/'cut',address,'ret',lambda s:overwrite(s,1))
    torn=bank(path)
    backup=read(path,BACK+STRIDE)
    row['before'],row['torn']=map(sha,before[1:2]+torn[1:2])
    check(not word(torn[1]) and word(torn[1],20+112+8)==1 and
          all(torn[i]==before[i] for i in (0,2,3)),'中断未命中主槽或污染相邻槽')
    check(word(backup)==ACTIVE and word(backup,8)==1 and
          backup[16:16+RECORD]==before[1][:RECORD] and
          word(backup,4)==fnv(backup[8:16+RECORD]),'备份未完整提交')
    def choose_repair(s):
        ready(s)
        s.key('f8',80)
        time.sleep(.25)
        title_load(s)
        s.key('f8',80)
        time.sleep(.25)
        check('EVENT ROLLBACK SLOT' not in s.log() and s.state()['save_slots_1']==3,
              '标题或其他槽误触恢复')
        s.press('down')
        s.press('a')
        s.until(lambda:s.state()['menu_screen']==2 and s.state()['save_result']==1)
        choose(s,1)
    row['recovery_stop']=interrupt(path,folder/'cut-again',address,'f8',choose_repair)
    midway=bank(path)
    check(not word(midway[1]) and word(midway[1],20+112+8)==0 and
          read(path,BACK+STRIDE)==backup,'恢复中断时过早发布主槽或修改备份')
    with Session(folder/'retry',path) as s:
        row['summary']=recover(s,1,0)
        s.key('f8',80)
        time.sleep(.23)
        check(s.log().count('EVENT ROLLBACK SLOT')==1,'重复恢复')
    final=bank(path)
    row['restored']=sha(final[1])
    check(before==final and not word(read(path,BACK+STRIDE)),'恢复内容与保存前不一致')
    with Session(folder/'reload',path) as s:
        title_load(s)
        check('EVENT ROLLBACK AVAILABLE' not in s.log(),'恢复标志未清除')
        s.press('down')
        s.press('a')
        done(s)
        s.tap_to_phase('a',1)
        st=s.state()
        row['reloaded']={k:st[k] for k in ('habitat','energy','seen')}
        check(row['reloaded']==dict(habitat=0,energy=9,seen=0),'恢复后未回到旧进度')

def publish(path,folder,row):
    with Session(folder/'seed',path) as s:
        ready(s)
        s.start_field()
        menu(s,1)
        s.press('a')
        done(s)
    before=bank(path)
    row['backup_stop']=interrupt(path,folder/'cut',BACK+0x40000,'ret',lambda s:overwrite(s,0))
    check(bank(path)==before and not word(read(path,BACK)),'备份未完成已破坏主槽')
    with Session(folder/'commit',path) as s:
        overwrite(s,0)
        check('EVENT ROLLBACK AVAILABLE' not in s.log(),'半备份不应可恢复')
        s.press('ret')
        done(s)
    after=bank(path)
    row['before'],row['after']=sha(before[0]),sha(after[0])
    check(word(after[0])==MAGIC and word(after[0],20+112+8)==1 and
          after[1:]==before[1:] and not word(read(path,BACK)),'新提交无效或遗留事务')
    with Session(folder/'reload',path) as s:
        title_load(s)
        s.key('f8',90)
        time.sleep(.22)
        s.press('a')
        done(s)
        s.tap_to_phase('a',1)
        check(s.state()['habitat']==1 and 'EVENT ROLLBACK' not in s.log(),'新提交被旧备份回滚')
    # Offline corruption *after* success is not an interrupted save.
    with path.open('r+b') as f:
        f.seek(V3)
        f.write(bytes(4))
    tampered=bank(path)
    with Session(folder/'damaged',path) as s:
        title_load(s)
        s.key('f8',90)
        fresh_stats(s)
        check(s.state()['save_slots_0']==3 and 'EVENT ROLLBACK' not in s.log(),'事后损坏误恢复')
    check(bank(path)==tampered,'改写了无事务的坏档')

def legacy(path,folder,row):
    for kind,seed,label in [(1,fixture,'v2'),(2,previous_disk,'v3')]:
        p=path.with_name(label+'.ram')
        seed(p)
        old=sha(read(p,V2,4*0x70000))
        before=bank(p)
        r=row[label]={}
        r['stop']=interrupt(p,folder/('cut-'+label),V3+0x40000,'ret',lambda s:overwrite(s,0))
        with Session(folder/('recover-'+label),p) as s:
            r['summary']=recover(s,0,kind)
            import_slot(s,0)
            st=s.state()
            r['progress']={k:st[k] for k in ('atlas_seen','cleared_mask','map_book')}
            check((st['atlas_seen']==1690 if kind==1 else st['map_book']==11 and st['cleared_mask']==4095)
                  and 'EVENT IMPORT JOURNAL' in s.log(),'旧版进度恢复异常')
        check(bank(p)==before and sha(read(p,V2,4*0x70000))==old,'旧版原始记录发生变化')

def guards(path,folder,row):
    # Negative fixtures are offline variants of the recognised old v3 record.
    # Recompute the outer checksum to exercise the inner validation too.
    previous_disk(path)
    old=read(path,V3)
    rom=fnv((ROOT/'build/feather.gba').read_bytes())
    groups=[
        ('unpublished','wrong-slot','wrong-rom','bad-seal'),
        ('old-version','old-size','old-pointer','old-checksum'),
        ('new-version','new-size','new-rom','committed'),
    ]
    for n,names in enumerate(groups):
        p=path.with_name(f'guard{n}.ram')
        with p.open('xb') as f:
            f.truncate(128*1024*1024)
            for i,name in enumerate(names):
                primary=bytearray(old)
                put(primary,0,0)
                put(primary,12,rom)
                u=bytearray(STRIDE)
                struct.pack_into('<IIII',u,0,ACTIVE,0,i,rom)
                u[16:16+RECORD]=old[:RECORD]
                if name=='unpublished':put(u,0,0)
                if name=='wrong-slot':put(u,8,(i+1)%4)
                if name=='wrong-rom':put(u,12,rom^1)
                if name=='old-version':put(u,20,99)
                if name=='old-size':put(u,24,VM-1)
                if name=='old-pointer':
                    put(u,36+84,0x08000000)
                    put(u,32,fnv(u[36:36+VM]))
                if name=='old-checksum':put(u,32,word(u,32)^1)
                if name=='new-version':put(primary,4,99)
                if name=='new-size':put(primary,8,VM-1)
                if name=='new-rom':put(primary,12,0xdeadbeef)
                if name=='committed':primary[:]=old
                put(u,4,fnv(u[8:16+RECORD])^(name=='bad-seal'))
                f.seek(V3+i*STRIDE)
                f.write(primary)
                f.seek(BACK+i*STRIDE)
                f.write(u)
        before=bank(p)
        with Session(folder/f'guards-{n}',p) as s:
            title_load(s)
            for i,name in enumerate(names):
                choose(s,i)
                s.key('f8',80)
                time.sleep(.22)
                row[name]=s.state()[f'save_slots_{i}']
                check(row[name]==(2 if name=='committed' else 3),(name,row[name]))
            check('EVENT ROLLBACK' not in s.log() and not fresh_stats(s)['fault'],'错误恢复或故障')
        check(bank(p)==before,'拒绝回滚时修改了主槽')

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--case',choices=CASES)
    parser.add_argument('--out',type=Path,required=True)
    args=parser.parse_args()
    out=args.out.resolve()
    check(__debug__ and ROOT==BUILD_ROOT and current(ROOT),'需完整构建且不得禁用断言')
    check(not out.is_relative_to(ROOT),'请使用工程外的全新目录')
    out.mkdir(parents=True,exist_ok=False)
    data={'script':sha(Path(__file__).read_bytes()),'artifacts':artifacts(ROOT),
          'qemu':subprocess.check_output(['qemu-system-arm','--version'],text=True).splitlines()[0],
          'cases':{}}
    def save():
        (out/'summary.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    for name in ([args.case] if args.case else CASES):
        folder=out/name
        folder.mkdir()
        row=data['cases'][name]=dict(expected=CASES[name],status='FAIL')
        try:
            with tempfile.TemporaryDirectory(prefix='feather-undo-') as tmp:
                globals()[name](Path(tmp)/'session.ram',folder,row)
            for file in folder.glob('*/serial.log'):
                log=file.read_text(errors='replace')
                check('SELFTEST failures=0\n' in log and 'FAULT code=' not in log,str(file))
            row['status']='PASS'
        except Exception:
            row['error']=traceback.format_exc()
            traceback.print_exc()
        save()
        print(name,row['status'],flush=True)
    data['build_unchanged']=current(ROOT) and artifacts(ROOT)==data['artifacts']
    ok=data['build_unchanged'] and all(r['status']=='PASS' for r in data['cases'].values())
    data['status']='PASS' if ok else 'FAIL'
    save()
    return int(not ok)

if __name__=='__main__':
    raise SystemExit(main())
