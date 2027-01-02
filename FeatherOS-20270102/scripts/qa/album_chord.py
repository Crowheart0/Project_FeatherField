#!/usr/bin/python3
"""T25。以 photo_multisea.py import 已通过的证据目录为输入。
在正式构建根目录执行 python3 -B scripts/qa/album_chord.py --source 多图目录 --out 新目录。
每个组合键在一次 QMP 输入中按指定顺序发出，不改客体内存。只对临时副本另存。
"""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import struct
import subprocess
import sys
import tempfile
import time
import traceback

sys.path.insert(0,str(Path.cwd()/'scripts'))
from build_stamp import current,artifacts
from device_audit import capture,fresh_stats
from fieldbook_cases import menu,done
from qa.camera import album,turn
from qa.photo_save_roundtrip import digest,hashes,sea_address,SIDE
from qemu_session import Session,ROOT
from upgrade_cases import title_load

ORDERS={'enter-a':('ret','a'),'a-enter':('a','ret')}
PATTERNS=('list','series')

def check(value,detail):
    if not value:raise AssertionError(detail)

def file_hash(path):
    h=hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda:stream.read(1024*1024),b''):h.update(block)
    return h.hexdigest()

def meta(st,prefix):
    return [st[prefix+'_'+k] for k in ('meta','points','scene')]

def pixels(s,offset):
    path=s.runtime/'plates.raw'
    s.qmp('pmemsave',val=s.state_address+offset,size=12*SIDE,filename=str(path))
    raw=path.read_bytes()
    check(len(raw)==12*SIDE,'相册缓存长度错误')
    return [raw[i*SIDE:(i+1)*SIDE] for i in range(12)]

def screen(s,name,plate):
    """The detail screen displays rows 1..46 of the 48x48 plate at (39,32).
    Each pixel fills 2x2 cartridge pixels, exactly 5x5 pixels on the PL110."""
    time.sleep(.35)
    image=capture(s,name)
    check(image.size==(640,480),image.size)
    if plate is None:return None
    left,top=20+39*5//2,36+32*5//2
    rectangle=image.crop((left,top,left+48*5,top+46*5))
    actual=rectangle.tobytes()
    expected=bytearray()
    for y in range(1,47):
        line=bytearray()
        for color in struct.unpack_from('<48H',plate,96*y):
            line.extend(bytes(((color&31)<<3,((color>>5)&31)<<3,((color>>10)&31)<<3))*5)
        expected.extend(line*5)
    check(actual==expected,(name,'PL110 显示与海图像素不同',digest(actual),digest(expected)))
    return digest(actual)

def settle(s,detail,mode):
    def ready():
        st=s.state()
        return (st['phase']==23 and not st['book_page'] and st['photo_detail']==detail
                and st['photo_mode']==mode and not st['render_busy'])
    s.until(ready,timeout=9)
    return s.state()

def send_pair(s,order):
    # Session.set_keys sorts its inputs. Preserve chronological order instead.
    for down in (True,False):
        keys=list(order if down else reversed(order))
        s.events.append(dict(t=round(time.monotonic()-s.started,3),keys=keys,down=down))
        s.qmp('input-send-event',events=[dict(type='key',data=dict(
            down=down,key=dict(type='qcode',data=k))) for k in keys])
        time.sleep(.19)

def open_album(s,slot):
    title_load(s)
    for _ in range(slot):s.press('down')
    s.press('a')
    done(s)
    s.tap_to_phase('a',7)
    album(s)
    settle(s,0,0)

def exercise(path,folder,ref,offset,order,pattern,row):
    index=ref['last']
    best=index-30
    names=['first','last']+[f'print_{i}_3' for i in range(30,39)]
    original={k:meta(ref['fields'],k) for k in names}
    latest_meta=original['last']
    best_meta=original[f'print_{index}_3']
    check(latest_meta!=best_meta and ref['sea_planes'][9]!=ref['sea_planes'][best],
          '选择的样本必须有同鸟不同的最佳、最近海图')
    def unchanged(st,plates):
        check(st['record_count']==ref['fields']['record_count'] and st['last_id']==index+1,
              '组合键意外增加了照片或更改最近鸟种')
        check(all(meta(st,k)==m for k,m in original.items()),'非置顶元数据被修改')
        check([digest(p) for p in plates[:11]]==ref['sea_planes'][:11],
              '原始最佳、首拍或最近的海图被改写')
    def check_pin(st,plates,target,buffer):
        unchanged(st,plates)
        check(st['favorite']==(0 if target=='none' else index+1),'置顶鸟编号错误')
        expected={'best':best_meta,'latest':latest_meta,'none':[0,0,0]}[target]
        check(meta(st,'pinned')==expected,'照片内容、分数或场景记录不对应')
        # Unpinning clears ownership only. It does not copy an unrelated image.
        check(plates[11]==plates[buffer],('置顶底片与实际命令不一致',target,buffer))
    before=hashes(path)
    with Session(folder/'play',path) as s:
        open_album(s,1)
        s.press('ret')
        s.press('tab')
        st=settle(s,1,5)
        plates=pixels(s,offset)
        check(st['album_cursor']==index and [digest(p) for p in plates]==ref['sea_planes'],
              '临时盘不是预期的多海图样本')
        check(ref['pin']!=index,'该样本已置顶最近鸟种')
        row['latest_frame']=screen(s,'latest',plates[9])
        s.press('a')
        s.until(lambda:s.state()['favorite']==index+1)
        s.press('b')
        st=settle(s,0,0)
        check_pin(st,pixels(s,offset),'latest',9)
        screen(s,'start-list',None)
        target,buffer,detail='latest',9,0
        for n in range(1,4):
            if pattern=='list' and detail:
                s.press('b')
                detail=0
            start=settle(s,detail,0)
            check(start['album_cursor']==index,'游标偏移')
            check_pin(start,pixels(s,offset),target,buffer)
            prev=start['input_count']
            # PL050 delivers both key-down edges. Enter toggles the detail
            # page. In the list, A unpins any favourite of that species.
            # On the BEST detail page, A only unpins an exact match.
            for key in order:
                if key=='ret':
                    detail=1-detail
                elif target=='best' or (not detail and target=='latest'):
                    target='none'
                else:
                    target,buffer='best',best
            send_pair(s,order)
            s.until(lambda:s.state()['input_count']>=prev+2,timeout=8)
            end=settle(s,detail,0)
            check(end['input_count']==prev+2 and end['album_cursor']==index,'漏键、重复按键或切错鸟')
            plates=pixels(s,offset)
            check_pin(end,plates,target,buffer)
            entry=dict(step=n,before_detail=start['photo_detail'],after_detail=detail,
                       edges=end['input_count']-prev,target=target,favorite=end['favorite'],
                       pinned=meta(end,'pinned'),plate_sha256=digest(plates[11]))
            row['steps'].append(entry)
            entry['visible']=screen(s,f'step-{n}',plates[best] if detail else None)
        check(hashes(path)==before,'未另存前发生了磁盘写入')
        if detail:s.press('b')
        s.tap_to_phase('b',3)
        s.tap_to_phase('tab',7)
        menu(s,1)
        check(not s.state()['save_slots_2'],'第三槽必须为空')
        s.press('down')
        s.press('down')
        s.press('a')
        done(s)
        s.until(lambda:not any(s.stats().get(k,1) for k in ('kmask','iq','kq')))
    saved=hashes(path)
    check({k for k in saved if saved[k]!=before[k]}=={'2'},'另存污染了其他槽位')
    with Session(folder/'reload',path) as s:
        open_album(s,2)
        st=settle(s,0,0)
        plates=pixels(s,offset)
        check_pin(st,plates,target,buffer)
        s.press('ret')
        s.press('tab')
        settle(s,1,5)
        check(screen(s,'latest-after-boot',plates[9])==row['latest_frame'],'重启后最近照发生变化')
        if target=='best':
            turn(s,6)
            settle(s,1,6)
            row['pin_frame']=screen(s,'pinned-after-boot',plates[11])
            check(row['pin_frame']!=row['latest_frame'],'最佳与最近的显示应有区别')
        else:
            # The unused buffer may still contain a previous plate. PINNED
            # must be skipped once its metadata has been cleared.
            s.press('right')
            s.until(lambda:not s.state()['render_busy'])
            check(s.state()['photo_mode'] in (0,7),'已取消的置顶页仍可见')
        check(not fresh_stats(s)['fault'],'读档后发生故障')
    check(hashes(path)==saved,'重读改变了磁盘记录')
    row.update(reloaded=target,saved_slot=saved['2'])

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--source',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--order',choices=ORDERS)
    p.add_argument('--pattern',choices=PATTERNS)
    args=p.parse_args()
    src,out=args.source.resolve(),args.out.resolve()
    check(__debug__ and ROOT==Path.cwd().resolve() and current(ROOT),'请在完成构建的工程根目录启用断言')
    check(not out.is_relative_to(ROOT) and not out.is_relative_to(src),'需使用工程与样本以外的新目录')
    evidence=json.loads((src/'case.json').read_text())
    ref=json.loads((src/'expected.json').read_text())
    build=artifacts(ROOT)
    disk=src/'case.ram'
    check(evidence['action']=='import' and evidence['status']=='PASS' and evidence['build']==build,
          '须提供同版已验证的多海图导入样本')
    check(evidence['slots']==hashes(disk) and 30<=ref['last']<=38 and
          len(set(ref['sea_planes'][9:12]))==3,'样本摘要不符或海图不可区分')
    offset=sea_address(ROOT)
    out.mkdir(parents=True,exist_ok=False)
    data=dict(script=file_hash(Path(__file__)),artifacts=build,seed=file_hash(disk),species=ref['last'],
              shots=ref['fields']['record_count'],latest=ref['sea_planes'][9],
              best=ref['sea_planes'][ref['last']-30],qemu=subprocess.check_output(
                  ['qemu-system-arm','--version'],text=True).splitlines()[0],cases={})
    def save():
        (out/'summary.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    for pattern in ([args.pattern] if args.pattern else PATTERNS):
        for name in ([args.order] if args.order else ORDERS):
            label=pattern+'-'+name
            folder=out/label
            folder.mkdir()
            row=data['cases'][label]=dict(keys=ORDERS[name],steps=[],status='FAIL')
            try:
                with tempfile.TemporaryDirectory(prefix='feather-album-') as tmp:
                    path=Path(tmp)/'album.ram'
                    shutil.copyfile(disk,path)
                    exercise(path,folder,ref,offset,ORDERS[name],pattern,row)
                for key in ('play','reload'):
                    serial=(folder/key/'serial.log').read_text(errors='replace')
                    check('SELFTEST failures=0\n' in serial and 'FAULT code=' not in serial,key)
                row['status']='PASS'
            except Exception:
                row['error']=traceback.format_exc()
                traceback.print_exc()
            save()
            print(label,row['status'],[i['target'] for i in row['steps']],flush=True)
    data['unchanged']=file_hash(disk)==data['seed'] and current(ROOT) and artifacts(ROOT)==build
    ok=data['unchanged'] and all(v['status']=='PASS' for v in data['cases'].values())
    data['status']='PASS' if ok else 'FAIL'
    save()
    return int(not ok)

if __name__=='__main__':raise SystemExit(main())
