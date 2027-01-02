#!/usr/bin/python3
"""课程终验实拍盘 → 新版导入、另存、冷启动及曝光边界。只用新建的测试盘。"""
import argparse
import json
from pathlib import Path
import subprocess
import sys

sys.dont_write_bytecode = True
QA = Path(__file__).resolve().parent
ROOT = QA.parents[1]
from check_photo_backup import CURRENT_ROM, inspect
from photo_import_boundaries import fnv
from photo_save_roundtrip import VERSIONS, sea_address

COURSE_KERNEL = 'e09e03707fa5af4ae3179d28f46d24bcab80f28e58dba071510d6348c7d7b70c'


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--old', type=Path, required=True, help='已完整构建且可信的课程终验工程')
    p.add_argument('--out', type=Path, required=True, help='两份工程以外的新目录')
    args = p.parse_args()
    old, out = args.old.resolve(), args.out.resolve()
    if not __debug__ or old == ROOT or any(out.is_relative_to(r) for r in (old, ROOT)):
        p.error('需要启用断言，旧、新工程应独立，输出应在两者之外')

    # The story driver must actually use the old project's QMP harness.
    # All later QEMU runs are separate processes, never concurrent.
    sys.path.insert(0, str(old/'scripts'))
    from build_stamp import current, artifacts
    from run import ROOT as driver_root
    from qa.story_check import play
    assert driver_root == old and current(old) and current(ROOT), '请先核对两个完整构建'
    previous, updated = artifacts(old), artifacts(ROOT)
    hash_text, digest = VERSIONS['course']
    assert previous['kernel.elf'] == COURSE_KERNEL and previous['feather.gba'] == digest
    assert sea_address(old) == 0x17f64
    assert fnv((old/'build/feather.gba').read_bytes()) == int(hash_text, 16)
    target = (updated['feather.gba'], fnv((ROOT/'build/feather.gba').read_bytes()))
    assert target[0] != digest and target[1] != int(hash_text, 16)
    assert CURRENT_ROM == target, '请核对新版发布卡带 SHA-256 与存档标识'

    out.mkdir(parents=True, exist_ok=False)
    result = dict(old=previous, new=updated, status='INCOMPLETE', steps=[], slots=[])
    def record():
        (out/'summary.json').write_text(json.dumps(result, indent=2)+'\n')
    def run(step, script, *options):
        print(step, flush=True)
        subprocess.run([sys.executable, '-B', QA/script, *options], cwd=ROOT, check=True)
        result['steps'].append(step)
        record()
    def check_slot(folder, disk, slot):
        record_info = inspect(disk, folder/'build/feather.gba', slot)
        result['slots'].append(dict(path=str(disk.relative_to(out)), **record_info))
    record()
    seeds, imported = out/'seeds', out/'import'
    run('course-seed', 'photo_save_roundtrip.py', 'seed', '--old-version', 'course',
        '--project', old, '--out', seeds)
    run('course-import', 'photo_save_roundtrip.py', 'import', '--old-version', 'course',
        '--project', ROOT, '--source', seeds, '--out', imported)
    for kind in ('land', 'sea'):
        check_slot(old, seeds/kind/'original.ram', 1)
        check_slot(ROOT, imported/kind/'copy.ram', 2)
    run('course-exposure', 'exposure_import.py', '--course', seeds/'sea/original.ram', out/'exposure')
    exposure = json.loads((out/'exposure/summary.json').read_text())
    assert exposure['status'] == 'PASS' and len(exposure['groups']) == 2
    assert all(g['kind'] == 'course' and len(g['cases']) == 4 for g in exposure['groups'])
    story = out/'course-story.ram'
    play(out/'story-seed', story)
    result['steps'].append('story-seed')
    run('story-import', 'stories_import.py', '--version', 'course', story, out/'story-import')
    assert current(old) and current(ROOT) and artifacts(old) == previous and artifacts(ROOT) == updated
    result['status'] = 'PASS'
    record()
    print('PASS 课程终验版陆地与海上实拍、曝光边界、两种委托进度、另存与冷启动')


if __name__ == '__main__':
    main()
