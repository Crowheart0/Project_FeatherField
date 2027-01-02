#!/usr/bin/env python3
"""Package a reviewable submission without temporary files or generated frame dumps."""
import argparse, hashlib, json, re, zipfile
from pathlib import Path
from verify_results import validate

ROOT = Path(__file__).resolve().parents[1]
PLACEHOLDER_ID = '待填写学号'
PLACEHOLDER_NAME = '待填写姓名'


def release_inputs(root,run,include_video=False):
    """Use precisely the same files when publishing and verifying a build."""
    files = []
    for folder in ['src', 'scripts', 'resources', 'docs', 'tests']:
        for path in (root / folder).rglob('*'):
            relative = path.relative_to(root)
            if not path.is_file() or '__pycache__' in path.parts or path.suffix == '.pyc':
                continue
            if str(relative).replace('\\', '/').startswith('tests/single/'):
                continue
            if str(relative).replace('\\', '/').startswith('tests/demo/'):
                continue
            if relative.parts[:2] == ('tests','results'):
                # Keep the linked evidence only. Local history stays on disk.
                if relative.parts[2] not in {run,'results.md','results.json','serial.log','run.json','junit.xml'}:
                    continue
            if relative.parts[:2] == ('tests','reproduction') and relative.name != 'clean-source.json':
                continue
            if path.suffix.lower() in {'.ram','.mp4'} or path.name in {'saves.bin','saves.bin.lock'}:
                continue
            files.append(path)
    files += [root / n for n in ['README.md', 'report.md', 'Makefile', 'build/kernel.elf',
                                 'build/inputs.json', 'build/kernel.bin', 'build/feather.gba', 'build/music.pcm', 'build/effects.pcm']]
    files.append(root / 'demand.txt')
    for case in sorted((root/'tests/candidates').glob('Q[0-9][0-9].json')):
        logpath='build/qa/'+case.stem+'/serial.log'
        if logpath in case.read_text(encoding='utf8'):
            if not (root/logpath).is_file():
                raise SystemExit('Missing referenced serial log: '+logpath)
            files.append(root/logpath)
    if include_video:
        files.append(root / 'demo.mp4')
    files = sorted(set(files))
    return files


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--student-id', default=PLACEHOLDER_ID)
    p.add_argument('--name', default=PLACEHOLDER_NAME)
    p.add_argument('--out-dir', type=Path, default=ROOT / 'dist')
    p.add_argument('--write-manifest',action='store_true',
                   help='After verification, refresh SHA256SUMS.json in the project root')
    p.add_argument('--include-video', action='store_true',
                   help='Only include an already approved demo; never records a video')
    p.add_argument('--strict', action='store_true',
                   help='Fail when the identity is still a placeholder or the demo is not included')
    a = p.parse_args()
    for value in [a.student_id, a.name]:
        if not value or re.search(r'[\\/:*?"<>|\x00-\x1f]', value):
            p.error('学号与姓名不能包含路径或文件系统保留字符')
    strict_issues = []
    if a.student_id == PLACEHOLDER_ID or a.name == PLACEHOLDER_NAME or '待填写' in a.student_id + a.name:
        strict_issues.append('identity is a placeholder')
    if not a.include_video:
        strict_issues.append('demo.mp4 is not included (pass --include-video)')
    if strict_issues and a.strict:
        raise SystemExit('Strict packaging refused: ' + '; '.join(strict_issues))
    required = ['README.md', 'report.md', 'build/kernel.elf', 'build/feather.gba', 'tests/results/results.json']
    if a.include_video:
        required.append('demo.mp4')
        if a.strict:
            from verify_demo import verify
            try:verify(ROOT)
            except Exception as exc:raise SystemExit('Strict demo validation failed: '+str(exc)) from exc
    for name in required:
        if not (ROOT / name).is_file():
            raise SystemExit('Missing required artifact: ' + name)
    from build_stamp import current
    if not current(ROOT):
        raise SystemExit('Build stamp is missing or stale. Run scripts/build.py before packaging.')
    run = validate(ROOT)
    files = release_inputs(ROOT,run,a.include_video)
    stem = f'{a.student_id}_{a.name}_Project'
    out = a.out_dir.resolve()
    out.mkdir(exist_ok=True, parents=True)
    target = out / (stem + '.zip')
    manifest = {str(f.relative_to(ROOT)).replace('\\', '/'): hashlib.sha256(f.read_bytes()).hexdigest()
                for f in files}
    if target.exists():
        raise SystemExit('Archive already exists. Use a new --out-dir to preserve history.')
    with zipfile.ZipFile(target, 'x', zipfile.ZIP_DEFLATED, compresslevel=6) as z:
        for f in files:
            z.write(f, stem + '/' + str(f.relative_to(ROOT)).replace('\\', '/'))
        z.writestr(stem + '/SHA256SUMS.json', json.dumps(manifest, ensure_ascii=False, indent=2) + '\n')
    with zipfile.ZipFile(target) as z:
        bad = z.testzip()
        if bad:
            raise RuntimeError('ZIP integrity failed: ' + bad)
        for name, expected in manifest.items():
            if hashlib.sha256(z.read(stem+'/'+name)).hexdigest()!=expected:
                raise RuntimeError('Archive differs from input: '+name)
        if a.write_manifest:
            (ROOT/'SHA256SUMS.json').write_bytes(z.read(stem+'/SHA256SUMS.json'))
    print(f'Created {target} ({target.stat().st_size:,} bytes, {len(files)} files)')
    if not a.include_video:
        print('Video deferred by user: this development package intentionally excludes all demo recordings.')
    if any('待填写' in x for x in (a.student_id, a.name)):
        print('Identity is pending: fill report and video author, then repackage before submission.')


if __name__ == '__main__':
    main()
