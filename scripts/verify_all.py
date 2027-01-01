#!/usr/bin/env python3
"""Run all three suites or produce a verified index without rerunning them."""
import argparse
from collections import Counter
import json
import subprocess
import sys
from pathlib import Path

from build_stamp import artifacts, current
from test import ALL
from verify_results import validate
from qa import camera, runner

ROOT = Path(__file__).resolve().parents[1]
GROUPS = [
    ('常规回归', 'results', list(ALL)),
    ('摄影专项', 'photography', [f'CAM-{i:02}' for i in range(1, len(camera.CAT)+1)]),
    ('补充测试', 'candidates', list(runner.CAT)),
]


def load(path):
    return json.loads(path.read_text(encoding='utf8'))


def collect():
    """Refuse mixed builds, stale single-case results, missing tests or duplicate IDs."""
    validate(ROOT)
    build = artifacts(ROOT)
    if not current(ROOT):
        raise ValueError('Run scripts/build.py and repeat the tests')
    rows, counts, ids = [], {}, set()
    for title, folder, expected in GROUPS:
        directory = ROOT / 'tests' / folder
        group = load(directory / 'results.json')
        if [r['id'] for r in group] != expected:
            raise ValueError(f'Wrong IDs in {folder}')
        for item in group:
            cid = item['id']
            if cid in ids or item['status'] not in ('PASS', 'PARTIAL', 'BLOCKED', 'FAIL'):
                raise ValueError(f'Invalid record for {cid}')
            ids.add(cid)
            if folder != 'results' and item != load(directory / f'{cid}.json'):
                raise ValueError(f'Summary and latest result differ for {cid}')
            if folder == 'photography' and item['build'] != build:
                raise ValueError(f'Stale photo result {cid}')
            if folder == 'candidates' and item['stamp'] != runner.stamp(int(cid[1:])):
                raise ValueError(f'Stale candidate result {cid}')
            fields = ('id', 'purpose', 'command', 'expected', 'actual', 'environment', 'status')
            record = {key:item[key] for key in fields}
            if not all(record.values()):
                raise ValueError(f'Incomplete record {cid}')
            record['group'] = title
            rows.append(record)
        counts[title] = Counter(item['status'] for item in group)
    return build, rows, counts


def report():
    build, rows, counts = collect()
    out = ROOT / 'tests/verification'
    out.mkdir(exist_ok=True)
    runner.write(out / 'index.json', dict(build=build, groups=counts, tests=rows))
    lines = ['# 羽野手记测试总表', '',
             '下方链接分别列出每项的目的、运行方法、预期与实测。[统一 JSON 记录](index.json)可按编号检索。',
             '', '| 测试组 | 总数 | 通过 | 失败 | 部分验证 | 受阻 |', '|---|---:|---:|---:|---:|---:|']
    total = Counter()
    for title, folder, _ in GROUPS:
        c = counts[title]
        total.update(c)
        lines.append(f"| [{title}](../{folder}/results.md) | {sum(c.values())} | {c['PASS']} | {c['FAIL']} | {c['PARTIAL']} | {c['BLOCKED']} |")
    lines.append(f"| 合计 | {len(rows)} | {total['PASS']} | {total['FAIL']} | {total['PARTIAL']} | {total['BLOCKED']} |")
    lines.extend(['', '不同组可能使用同一段游戏流程，计数按独立编号。摄影 CAM-10 和补测 Q38 使用宿主像素检查，设备行为在自制内核下验证。', ''])
    for row in rows:
        if row['status'] == 'PASS':
            continue
        actual = row['actual']
        if isinstance(actual, dict):
            actual = actual.get('summary') or actual.get('exception') or str(actual)[:280]
        lines.append(f"- **{row['id']} {row['status']}**　{actual}")
    lines.extend(['', '可用 `python3 scripts/verify_all.py --case 编号` 单独重测。', '',
                  '本轮卡带 SHA-256 为 `'+build['feather.gba']+'`。'])
    (out / 'index.md').write_text('\n'.join(lines)+'\n',encoding='utf8')
    print(f"{len(rows)} IDs, {dict(total)}")
    return int(total['PASS'] != len(rows))


def main():
    p = argparse.ArgumentParser()
    op = p.add_mutually_exclusive_group()
    op.add_argument('--summary',action='store_true',help='validate the three existing suites')
    op.add_argument('--list',action='store_true')
    op.add_argument('--case',choices=[cid for _,_,ids in GROUPS for cid in ids])
    p.add_argument('--jobs',type=int,default=2)
    args = p.parse_args()
    if not __debug__ or args.jobs < 1:
        p.error('Use a positive job count with assertions enabled')
    if args.list:
        for _,_,ids in GROUPS:
            print(*ids,sep='\n')
        return 0
    cmd=[sys.executable,'scripts/test.py']
    if args.case:
        return subprocess.call(cmd+['--case',args.case],cwd=ROOT)
    if args.summary:
        return report()
    # Q12 and Q40 use the verified baseline report. Keep all runs serial
    # across groups so a second group never overwrites a live evidence file.
    failed = False
    for options in (['--jobs',str(args.jobs)], ['--photos'], ['--candidates','--jobs',str(args.jobs)]):
        code = subprocess.call(cmd+options,cwd=ROOT)
        failed |= bool(code)
    return int(report() or failed)


if __name__=='__main__':
    sys.exit(main())
