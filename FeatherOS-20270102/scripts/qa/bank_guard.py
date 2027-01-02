#!/usr/bin/python3
"""T01/T03/T04. 从完成构建的工程根目录运行
python3 -B scripts/qa/bank_guard.py --out 工程外新目录 [--case T04]。
只使用合成旧档及真实游戏按键保存的临时盘。在线只读，监视点只暂停机器。
"""
import argparse
import json
from pathlib import Path
import subprocess
import tempfile
import time
import traceback

import rollback as rb
from rollback import (ROOT, BUILD_ROOT, V2, V3, BACK, STRIDE, MAGIC, ACTIVE, RECORD,
                      Session, check, word, sha, read, interrupt, overwrite, fixture,
                      previous_disk, current, artifacts, ready, title_load, choose,
                      capture, menu, done, fresh_stats)
from qa.device import snap

CASES={
    'T01':'旧空槽列表 F9 后必须显示新档。A 不确认写入，F8 不可在保存页恢复，旧档区及全部备份不变。',
    'T03':'四槽分别保存退出、恢复旧确认、重新确认。四笔中断倒序交错修复，只能改变选中主槽和对应事务。',
    'T04':'旧档确认、损坏和空槽列表 F5 后，用 F8 改变实际槽状态。F9 必须重读，普通坏档不得恢复或直接导入。',
}

def banks(path):
    # Include all unused padding between the v2 bank and the first v3 slot.
    data=read(path,V2,BACK+4*STRIDE-V2)
    return {'v2':data[:V3-V2],**{
        name+str(i+1):data[start-V2+i*STRIDE:start-V2+(i+1)*STRIDE]
        for name,start in [('slot',V3),('undo',BACK)] for i in range(4)}}

class Disk:
    def __init__(self,path,row):
        self.path=path
        self.row=row
        self.prev=banks(path)
        check(word(self.prev['v2'])==MAGIC,'必须保留非空旧档')
        row['before']={k:sha(b) for k,b in self.prev.items()}
        row['checks']=[]

    def verify(self,label,slot=None,kind=None):
        now=banks(self.path)
        changed={k for k in now if self.prev[k]!=now[k]}
        item=dict(action=label,changes={k:sha(now[k]) for k in sorted(changed)})
        self.row['checks'].append(item)
        check('v2' not in changed,('2 MiB 旧档区域或填充改变',label))
        if slot is None:
            check(not changed,('只读交互改变磁盘',label,changed))
        else:
            primary,undo='slot'+str(slot+1),'undo'+str(slot+1)
            item.update(slot=slot+1,kind=kind)
            check(primary in changed and changed<={primary,undo},('更改了未选择的槽',label,changed))
            a,b=now[primary],now[undo]
            if kind=='cut':
                check(not word(a) and word(b)==ACTIVE and word(b,8)==slot and
                      b[16:16+RECORD]==self.prev[primary][:RECORD],('中断记录无效',label))
            elif kind=='recover':
                prior=self.prev[undo]
                check(word(prior)==ACTIVE and not word(b) and prior[4:]==b[4:] and
                      a[:RECORD]==prior[16:16+RECORD] and a[RECORD:]==self.prev[primary][RECORD:],
                      ('F8 没有精确还原，或改动了事务标志之外的备份内容',label))
            else:
                check(kind=='save' and word(a)==MAGIC and not word(b),('主槽未提交',label))
                if word(self.prev[primary])==MAGIC and word(self.prev[primary],4)==3:
                    check(word(b,8)==slot and b[16:16+RECORD]==self.prev[primary][:RECORD],
                          ('前一版本不是本槽备份',label))
        self.prev=now
        self.row['after']={k:sha(b) for k,b in now.items()}

def wait_screen(s,screen):
    def stable():
        st=s.state()
        return st['phase']==13 and st['menu_screen']==screen and not st['save_request'] and not st['render_busy']
    s.until(stable,timeout=10)
    time.sleep(.18)

def flags(s):
    st=s.state()
    return [st[f'save_slots_{i}'] for i in range(4)]

def restore(s,screen,slot):
    snap(s,True)
    wait_screen(s,screen)
    st=s.state()
    check(st['menu_row']==slot and not st['quit_after_save'] and not st['save_result'],
          ('恢复遗留错误或旧授权',slot,st['menu_row'],st['menu_screen']))
    return flags(s)

def f8(s,disk,slot):
    choose(s,slot)
    wait_screen(s,2)
    check(flags(s)[slot]==3,'仅应选择已确认中断的槽')
    tag=f'EVENT ROLLBACK SLOT {slot+1}\n'
    previous=s.log().count(tag)
    s.key('f8',80)
    s.until(lambda:s.log().count(tag)==previous+1,timeout=10)
    wait_screen(s,2)
    disk.verify('F8',slot,'recover')

def check_no_repair(s,disk,label):
    count=s.log().count('EVENT ROLLBACK SLOT ')
    s.key('f8',80)
    time.sleep(.3)
    check(s.log().count('EVENT ROLLBACK SLOT ')==count,label)
    disk.verify(label)

def cut_slot(disk,folder,slot):
    trace=interrupt(disk.path,folder,V3+STRIDE*slot+0x40000,'ret',
                    lambda s:overwrite(s,slot))
    disk.verify('watchpoint',slot,'cut')
    disk.row['checks'][-1].update(trace)

def t01(path,folder,row):
    fixture(path)
    disk=Disk(path,row)
    # Keep another real pending recovery throughout this scenario.
    cut_slot(disk,folder/'cut-v2',0)
    with Session(folder/'stale',path) as s:
        ready(s)
        s.start_field()
        menu(s,1)
        wait_screen(s,1)
        check(flags(s)==[3,3,4,0],flags(s))
        check_no_repair(s,disk,'F8 over pending slot on SAVE page')
        choose(s,3)
        snap(s)
        time.sleep(.25)
        s.press('b')
        s.tap_to_phase('b',1)
        s.observe()
        s.until(lambda:s.state()['phase']==1 and s.state()['record_count']==1)
        menu(s,1)
        choose(s,3)
        s.press('a')
        done(s)
        disk.verify('write once',3,'save')
        check(set(disk.row['checks'][-1]['changes'])=={'slot4'},'空槽首次保存不应更改备份')
        new=flags(s)[3]
        check(new>>31 and new&255==1,'新记录未生效')
        row['after_f9']=restore(s,1,3)
        check(row['after_f9']==[3,3,4,new],row['after_f9'])
        s.press('a')
        wait_screen(s,10)
        capture(s,'requires-enter')
        disk.verify('F9 and one A')
    with Session(folder/'cold',path) as s:
        title_load(s)
        check(flags(s)==row['after_f9'],'冷启动看到过期槽')
        choose(s,3)
        s.press('a')
        done(s)
        s.tap_to_phase('a',1)
        check(s.state()['record_count']==1,'新记录被旧快照覆盖')
    disk.verify('cold read')

def t03(path,folder,row):
    fixture(path)
    disk=Disk(path,row)
    with Session(folder/'seed',path) as s:
        ready(s)
        s.start_field()
        for slot in range(4):
            menu(s,1)
            choose(s,slot)
            exists=flags(s)[slot]
            s.press('a')
            if exists:
                wait_screen(s,10)
                s.press('ret')
            done(s)
            disk.verify('seed',slot,'save')
            s.tap_to_phase('a',1)
            s.press('down')
        for slot in range(4):
            s.tap_to_phase('esc',13)
            wait_screen(s,0)
            s.press('up')
            s.press('a')
            wait_screen(s,12)
            s.press('a')
            wait_screen(s,1)
            choose(s,slot)
            s.press('a')
            wait_screen(s,10)
            check(s.state()['quit_after_save']==1,'未进入保存退出确认')
            snap(s)
            time.sleep(.24)
            disk.verify('F5 pending save and quit')
            s.key('ret',90)
            s.until(lambda:s.state()['phase']==0 and s.state()['magic']==0x46454154,timeout=10)
            ready(s)
            disk.verify('save and quit',slot,'save')
            restored=restore(s,1,slot)
            check(all(v>>31 for v in restored),'存在非正常主槽')
            s.press('ret')
            wait_screen(s,1)
            s.press('a')
            wait_screen(s,10)
            check(not s.state()['quit_after_save'],'旧退出意图被重复使用')
            disk.verify('F9 and stale Enter then A')
            capture(s,f'reconfirm-{slot+1}')
            s.press('ret')
            done(s)
            disk.verify('fresh Enter',slot,'save')
            s.tap_to_phase('a',1)
            s.press('down')
        check(not fresh_stats(s)['fault'],'无法继续操作')
    committed=disk.prev
    for i in range(4):
        cut_slot(disk,folder/f'cut-{i+1}',i)
    with Session(folder/'recover',path) as s:
        title_load(s)
        check('EVENT ROLLBACK AVAILABLE 15\n' in s.log() and flags(s)==[3]*4,'四槽中断未被识别')
        capture(s,'all-four')
        for i in (3,1,2,0):
            choose(s,i)
            snap(s)
            time.sleep(.23)
            f8(s,disk,i)
            after=flags(s)
            check(after[i]>>31 and restore(s,2,i)==after,('F9 回到了已修复前的列表',i))
            disk.verify('F9 from stale DAMAGED list')
        capture(s,'all-restored')
        check(all(v>>31 for v in flags(s)),'未恢复完整四槽')
    disk.verify('restart boundary')
    check(all(disk.prev[f'slot{i}']==committed[f'slot{i}'] for i in range(1,5)),'未还原至最终提交')

def t04(path,folder,row):
    fixture(path)
    prior=path.parent/'prior.ram'
    previous_disk(prior)
    # Build a mixed legacy fixture offline. The old v2 area stays non-empty.
    with path.open('r+b') as file:
        file.seek(V3+2*STRIDE)
        file.write(read(prior,V3))
    disk=Disk(path,row)
    cut_slot(disk,folder/'cut-v3',2)
    cut_slot(disk,folder/'cut-v2',0)
    with Session(folder/'lists',path) as s:
        title_load(s)
        check(flags(s)==[3,3,3,0] and 'EVENT ROLLBACK AVAILABLE 5\n' in s.log(),flags(s))
        choose(s,1)
        check_no_repair(s,disk,'ordinary damage is not a transaction')
        choose(s,3)
        snap(s)
        time.sleep(.24)
        f8(s,disk,2)
        row['empty_list']=restore(s,2,3)
        check(row['empty_list']==[3,3,2,0],row['empty_list'])
        disk.verify('F9 on empty row')
        choose(s,2)
        s.press('a')
        wait_screen(s,9)
        snap(s)
        time.sleep(.24)
        s.press('b')
        f8(s,disk,0)
        row['import_prompt']=restore(s,2,2)
        check(row['import_prompt']==[1,3,2,0],row['import_prompt'])
        capture(s,'mixed')
        s.press('a')
        wait_screen(s,9)
        check('EVENT IMPORT JOURNAL' not in s.log(),'旧确认未经再次授权执行导入')
        capture(s,'confirm-again')
        s.press('b')
        choose(s,1)
        s.press('a')
        s.until(lambda:s.state()['save_result']==1 and s.state()['menu_screen']==2)
        disk.verify('F9 on import confirmation and failed load')
    with Session(folder/'cold',path) as s:
        title_load(s)
        check(flags(s)==[1,3,2,0] and 'EVENT ROLLBACK' not in s.log(),'恢复后混合槽型异常')
    disk.verify('cold list')

def main():
    arg=argparse.ArgumentParser(description=__doc__)
    arg.add_argument('--out',type=Path,required=True)
    arg.add_argument('--case',choices=CASES)
    args=arg.parse_args()
    out=args.out.resolve()
    check(__debug__ and ROOT==BUILD_ROOT and current(ROOT),'先从完整构建执行，禁止关闭断言')
    check(not out.is_relative_to(ROOT),'指定工程外新目录')
    out.mkdir(parents=True,exist_ok=False)
    data=dict(script=sha(Path(__file__).read_bytes()),helper=sha(Path(rb.__file__).read_bytes()),
              artifacts=artifacts(ROOT),qemu=subprocess.check_output(['qemu-system-arm','--version'],
              text=True).splitlines()[0],cases={})
    def save():
        (out/'summary.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    for case in ([args.case] if args.case else CASES):
        folder=out/case
        folder.mkdir()
        row=data['cases'][case]=dict(expected=CASES[case],status='FAIL')
        try:
            with tempfile.TemporaryDirectory(prefix='ffbank-') as temp:
                {'T01':t01,'T03':t03,'T04':t04}[case](Path(temp)/'play.ram',folder,row)
            logs=list(folder.glob('*/serial.log'))
            check(logs,'缺少串口记录')
            for file in logs:
                log=file.read_text(errors='replace')
                check('SELFTEST failures=0\n' in log and 'FAULT code=' not in log,str(file))
            row.update(sessions=len(logs),status='PASS')
        except Exception:
            row['error']=traceback.format_exc()
            traceback.print_exc()
        save()
        print(case,row['status'],len(row.get('checks',[])),flush=True)
    data['build_unchanged']=current(ROOT) and artifacts(ROOT)==data['artifacts']
    ok=data['build_unchanged'] and all(v['status']=='PASS' for v in data['cases'].values())
    data['status']='PASS' if ok else 'FAIL'
    save()
    return int(not ok)

if __name__=='__main__':
    raise SystemExit(main())
