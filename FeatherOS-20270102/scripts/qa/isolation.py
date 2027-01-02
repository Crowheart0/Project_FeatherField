#!/usr/bin/env python3
"""Run from a built project with an unused external output directory.

Only the disposable copy receives single-test writes and dependency mutations.
A summary with PARTIAL results need not be rerun or promoted to PASS to check it.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import traceback

ROOT = Path(__file__).resolve().parents[2]
CASES = ('CAM-06', 'Q13', 'STORY-04')


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def save(path, data):
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False)+'\n', encoding='utf8')


def digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def scan(project):
    """Include all test inputs, stored reports, raw evidence and even empty dirs."""
    tests = project/'tests'
    result = {}
    for parent, dirs, files in os.walk(tests, onerror=raise_error):
        folder = Path(parent)
        if folder == tests and 'single' in dirs:
            dirs.remove('single')
        for name in dirs + files:
            f = folder/name
            require(not f.is_symlink(), f'Cannot audit external test link {f}')
            result[f.relative_to(tests).as_posix()] = None if f.is_dir() else digest(f)
    return result


def raise_error(exc):
    raise exc


def compare(before, after, step):
    changed = [k for k in before.keys() | after.keys()
               if k not in before or k not in after or before[k] != after[k]]
    require(not changed, f'{step}: changed tests/ entries {sorted(changed)[:12]}')


def stage(target):
    # Include current inputs and linkable objects, not saves, old single runs or videos.
    for folder in ('scripts', 'src', 'tests', 'build/game_assets'):
        def ignore(directory, names):
            return ['single'] if Path(directory) == ROOT/'tests' else []
        shutil.copytree(ROOT/folder, target/folder,
                        ignore=ignore if folder=='tests' else shutil.ignore_patterns('__pycache__','*.pyc'))
    names = ['inputs.json', 'kernel.elf', 'feather.gba', 'music.pcm', 'effects.pcm',
             'music.o', 'rom.o', 'effects.o', 'photo_layout.h']
    for name in names:
        shutil.copyfile(ROOT/'build'/name, target/'build'/name)
    for pattern in ('build/*.h', 'docs/province-bird-catalog.json',
                    'resources/music/*.wav', 'resources/game/*.py'):
        for f in ROOT.glob(pattern):
            dst = target/f.relative_to(ROOT)
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(f, dst)


def inspect_run(work, cid, stamp, stories):
    runs = list((work/'tests/single'/cid).glob('run-*'))
    require(len(runs) == 1, f'{cid}: expected exactly one fresh directory')
    run = runs[0]
    row = json.loads((run/(cid+'.json')).read_text(encoding='utf8'))
    require(row['id'] == cid and row['status'] == 'PASS' and row['actual'],
            f'{cid}: missing genuine passing record')
    require(row['stamp'] == stamp(), f'{cid}: stale build or script digest')
    raw = run/'evidence'
    if cid == 'CAM-06':
        actual = row['actual']
        require(len(actual['components']) == 5 and sum(actual['components']) == actual['total']
                and 0 < actual['total'] <= 100, 'CAM-06: inconsistent rating')
        for name in ('land/review.png', 'land/pin.png', 'reopen/reopen.png',
                     'land/events.json', 'reopen/events.json', 'land/serial.log', 'reopen/serial.log'):
            require((raw/name).stat().st_size > 0, f'CAM-06: empty {name}')
    elif cid == 'Q13':
        serial = raw/'serial.log'
        require(row['actual']['log'] == serial.relative_to(work).as_posix()
                and re.search(r'^EXTRA Q13 PASS ', serial.read_text(), re.M)
                and 'UI PASS' in row['actual']['summary'], 'Q13: serial or UI proof missing')
    else:
        files = raw/cid
        require(row['files'] == stories.evidence(files), 'STORY-04: incomplete evidence')
        require(row['actual'] == stories.observation(cid, (files/'output.log').read_text(), files),
                'STORY-04: mismatched layout count')
    return dict(status='PASS', record=(run/(cid+'.json')).relative_to(work).as_posix(),
                actual=row['actual'])


def probe(work, name, stamp):
    """Change a helper in the private copy, then require an exact round trip."""
    path = work/'scripts/qa'/name
    key = path.relative_to(work).as_posix()
    original = path.read_bytes()
    before = stamp()
    require(before['code'].get(key) == digest(path), f'Untracked helper {name}')
    try:
        path.write_bytes(original+b'\n')
        after = stamp()
        require(before != after and after['code'].get(key) == digest(path),
                f'Changing {name} failed to invalidate the old result')
        require(before['build'] == after['build'], f'Unexpected build change for {name}')
    finally:
        path.write_bytes(original)
    require(stamp() == before, f'{name}: source digest did not recover')
    return dict(helper=key, original=before['code'][key], changed=after['code'][key],
                restored=True)


def audit(out, state):
    original = scan(ROOT)
    save(out/'before.json', original)
    state['protected_entries'] = len(original)
    state['summary_files'] = {k:v for k,v in original.items()
                              if v and (k.startswith('verification/') or
                                        k.endswith(('/results.json','/results.md')))}
    with tempfile.TemporaryDirectory(prefix='feather-isolation-') as tmp:
        work = Path(tmp).resolve()
        require(not work.is_relative_to(ROOT), 'TMPDIR must be outside the project')
        stage(work)
        compare(original, scan(work), 'initial copy')
        sys.path.insert(0, str(work/'scripts'))
        import build_stamp
        from qa import camera, runner, stories
        require(runner.ROOT == work and runner.HERE == work/'scripts/qa', 'Wrong helper location')
        require(build_stamp.current(work), 'Build inputs are stale. Build once before this check.')
        stamps = {'CAM-06':lambda:camera.stamp(6), 'Q13':lambda:runner.stamp(13),
                  'STORY-04':lambda:stories.stamp('STORY-04')}
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', PYTHONPATH=str(work/'scripts'))
        try:
            for cid in CASES:
                cmd = [sys.executable,'-B','scripts/verify_all.py','--case',cid]
                with (out/(cid+'.log')).open('w',encoding='utf8') as log:
                    print(' '.join(cmd), file=log, flush=True)
                    result = subprocess.run(cmd,cwd=work,env=env,stdout=log,stderr=subprocess.STDOUT)
                snapshot = scan(work)
                save(out/(cid+'-after.json'),snapshot)
                compare(original,snapshot,cid)
                require(not (work/'build/qa'/cid).exists(), f'{cid}: wrote shared QA evidence')
                require(not result.returncode, f'{cid} failed, see {cid}.log')
                state['cases'][cid] = inspect_run(work,cid,stamps[cid],stories)
                print(f'{cid} PASS · single output verified, grouped evidence unchanged',flush=True)
            for cid, name, stamp in (
                ('Q35','longchecks.py',lambda:runner.stamp(35)),
                ('CAM-06','device.py',stamps['CAM-06']),
                ('CAM-01','camera_checks.h',lambda:camera.stamp(1)),
                ('CAM-10','compare.c',lambda:camera.stamp(10)),
                ('STORY-04','layout.c',stamps['STORY-04'])):
                state['mutations'][cid] = probe(work,name,stamp)
            compare(original,scan(work),'helper changes')
        finally:
            # Keep the logs, inputs, pixel checkpoints and JSON even when a case fails.
            if (work/'tests/single').exists():
                shutil.copytree(work/'tests/single',out/'tests/single',
                                ignore=shutil.ignore_patterns('*.wav','*.ppm','*.ram','*.lock'))
            final = scan(ROOT)
            save(out/'after.json',final)
            compare(original,final,'original project')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output',type=Path)
    args = parser.parse_args()
    out = args.output.resolve()
    if not __debug__ or out.is_relative_to(ROOT) or out.exists():
        parser.error('Enable assertions and supply a new external output directory')
    out.mkdir(parents=True,exist_ok=False)
    state = dict(status='FAIL',cases={},mutations={})
    try:
        audit(out,state)
        state['status']='PASS'
    except Exception:
        state['error']=traceback.format_exc()
        (out/'failure.log').write_text(state['error'],encoding='utf8')
        raise
    finally:
        save(out/'summary.json',state)
    print(f"PASS 3 isolated reruns, 5 helper mutations, {state['protected_entries']} protected entries")


if __name__ == '__main__':
    main()
