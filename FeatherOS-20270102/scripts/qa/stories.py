"""Serial execution of the four existing field-story checks and their evidence."""
import argparse
from datetime import datetime, timezone
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import time
import traceback

from build_stamp import current
from run import ROOT
from qa.runner import HERE, digest, input_stamp, single_dir, write

REPORT = ROOT / 'tests/stories'
CAT = {
    'STORY-01': ('story_arm', '在独立 ARM 测试内核枚举十二站的委托与观察点',
                 '24 条委托和 12 处观察点断言全部通过，内核自检无故障'),
    'STORY-02': ('story_check', '南汇领章、改选、拍鸭、保存、交付，三次冷启动读双槽',
                 '同一张优惠券只用一次，委托和回信持久化，输入和屏幕证据齐全'),
    'STORY-03': ('story_hearts', '选择另一条委托，回退快照，赴约、领礼并签约，重启后再调查',
                 '三颗心、回信、礼物及船员不丢失，F5 和 F9 恢复原目标'),
    'STORY-04': ('story_layout', '宿主调用实际游戏绘制代码，扫描标题、对话、线索和相册',
                 '至少检查 1710 个 240×160 画面，文字越界或重叠为零'),
}


def stamp(cid):
    files = [HERE/'stories.py', HERE/(CAT[cid][0]+'.py')]
    if cid == 'STORY-01':
        files += [HERE/n for n in ('story_guest.c','guest.py','guest.c','camera_checks.h')]
    if cid == 'STORY-03':
        files += [HERE/n for n in ('story_check.py','device.py','disk.py')]
    if cid == 'STORY-04':
        files.append(HERE/'layout.c')
    return input_stamp(files)


def evidence(folder):
    return {p.relative_to(folder).as_posix():digest(p) for p in sorted(folder.rglob('*'))
            if p.is_file()}


def validate(directory, item):
    cid = item['id']
    if item['stamp'] != stamp(cid):
        raise ValueError('Stale story result '+cid)
    batch = item['batch']
    if not re.fullmatch(r'run-\d{8}-\d{6}-\d{6}', batch):
        raise ValueError('Invalid story batch '+cid)
    folder = directory/batch/cid
    if not item.get('files') or item['files'] != evidence(folder):
        raise ValueError('Changed or missing story evidence '+cid)


def observation(cid, log, folder):
    if cid == 'STORY-01':
        assert 'PASS 24 tasks and 12 lookouts' in log
        return ' / '.join(re.findall(r'^EXTRA (?:STORY|HIDE) PASS .*$', log, re.M))
    if cid == 'STORY-04':
        match = re.search(r'^pages=(\d+) text_issues=0$', log, re.M)
        assert match and int(match[1]) >= 1710 and any(folder.rglob('*.png'))
        return match[0]
    boots, count, marker = {
        'STORY-02': (3, 18, 'PASS three boots'),
        'STORY-03': (2, 7, 'PASS 3 hearts'),
    }[cid]
    assert len(list(folder.rglob('*.png'))) >= count
    for name in ('events.json', 'serial.log'):
        logs = list(folder.rglob(name))
        assert len(logs) == boots and all(p.stat().st_size for p in logs)
    return next(line for line in log.splitlines() if line.startswith(marker))


def run(cid, batch, report):
    name, purpose, expected = CAT[cid]
    dest = report/batch/cid
    dest.mkdir(parents=True, exist_ok=False)
    start = time.monotonic()
    row = dict(id=cid, purpose=purpose, expected=expected, batch=batch, stamp=stamp(cid),
               command='python3 scripts/test.py --case '+cid,
               environment='Linux / native renderer' if cid == 'STORY-04' else 'QEMU ARM / FeatherOS')
    log = dest/'output.log'
    try:
        with tempfile.TemporaryDirectory(prefix='feather-stories-') as tmp:
            capture = Path(tmp)/'capture'
            cmd = [sys.executable,'-B',str(HERE/(name+'.py'))]
            if cid != 'STORY-01':
                cmd.append(str(capture))
            with log.open('w',encoding='utf8') as out:
                result = subprocess.run(cmd, cwd=ROOT, stdout=out, stderr=subprocess.STDOUT)
            # Preserve input, UART, observed game states and images, never the RAM disk.
            for path in capture.rglob('*'):
                if path.is_file() and path.suffix in ('.png','.json','.log'):
                    target = dest/path.relative_to(capture)
                    target.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copyfile(path, target)
        text = log.read_text(encoding='utf8')
        if result.returncode:
            raise RuntimeError(text[-800:] or f'Exit {result.returncode}')
        summary = observation(cid, text, dest)
        assert summary and stamp(cid) == row['stamp'] and current(ROOT)
        row.update(status='PASS', actual=summary)
    except Exception:
        row.update(status='FAIL', actual=traceback.format_exc()[-1200:])
    row.update(seconds=round(time.monotonic()-start,2), files=evidence(dest))
    write(report/(cid+'.json'), row)
    print(cid, row['status'], row['actual'], flush=True)
    return row


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--stories',action='store_true')
    parser.add_argument('--case',choices=CAT)
    parser.add_argument('--list',action='store_true')
    args = parser.parse_args()
    if args.list:
        print(*CAT,sep='\n')
        return 0
    if not __debug__:
        parser.error('assertions required')
    if not current(ROOT):
        subprocess.run([sys.executable,'scripts/build.py'],cwd=ROOT,check=True)
    if args.case:
        report = single_dir(args.case)
        return int(run(args.case, 'evidence', report)['status'] != 'PASS')
    batch = datetime.now(timezone.utc).strftime('run-%Y%m%d-%H%M%S-%f')
    rows = [run(cid, batch, REPORT) for cid in CAT]
    write(REPORT/'results.json',rows)
    lines = ['# 同行与秘境专项', '',
             '整组用 `python3 scripts/test.py --stories`。下表列出单项命令和本批次的完整记录。','',
             '|编号|结果|目的|预期|实测|命令|证据|','|---|---|---|---|---|---|---|']
    for row in rows:
        cid = row['id']
        cells = [f'[{cid}]({cid}.json)',row['status'],row['purpose'],row['expected'],
                 row['actual'],'`'+row['command']+'`',f'[日志]({batch}/{cid}/output.log)']
        lines.append('| '+' | '.join(v.replace('|','&#124;').replace('\n',' ') for v in cells)+' |')
    (REPORT/'results.md').write_text('\n'.join(lines)+'\n',encoding='utf8')
    return int(any(row['status'] != 'PASS' for row in rows))
