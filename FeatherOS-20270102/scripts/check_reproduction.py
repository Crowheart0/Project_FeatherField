#!/usr/bin/env python3
"""Extract a submission to fresh Linux storage, discard binaries, rebuild and retest."""
import argparse, hashlib, json, re, shutil, subprocess, tempfile, time, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_freshest(project):
    """Compare contents, ignoring timestamps, older runs and local test files."""
    from package import release_inputs
    meta = json.loads((ROOT/'tests/results/run.json').read_text(encoding='utf8'))
    expected = {p.relative_to(ROOT).as_posix():sha(p) for p in
                release_inputs(ROOT,meta['evidence'],(project/'demo.mp4').is_file())}
    manifest = json.loads((project/'SHA256SUMS.json').read_text(encoding='utf8'))
    if not expected or manifest != expected:
        raise SystemExit('Archive manifest differs from current package inputs. Rebuild the archive.')
    actual = {p.relative_to(project).as_posix():sha(p) for p in project.rglob('*')
              if p.is_file() and p!=project/'SHA256SUMS.json'}
    if actual != expected:
        raise SystemExit('Archive contents do not match SHA256SUMS.json.')


def check_docs(project):
    listing = subprocess.run(['python3', 'scripts/test.py', '--list'], cwd=project,
                             capture_output=True, text=True, check=True)
    ids = [line.strip() for line in listing.stdout.splitlines() if line.strip()]
    doc = (project / 'docs/test-cases.md').read_text(encoding='utf-8')
    rows = re.findall(r'^\|\s*([A-Z][A-Z0-9-]*)\s*\|', doc, re.M)
    claim = re.search(r'统一入口登记\s*(\d+)\s*项', doc)
    if len(rows) != len(set(rows)):
        raise SystemExit('docs/test-cases.md contains duplicate IDs')
    if set(rows) != set(ids):
        missing = sorted(set(ids) - set(rows))
        extra = sorted(set(rows) - set(ids))
        raise SystemExit(f'docs/test-cases.md disagrees with --list: missing={missing[:8]} extra={extra[:8]}')
    if not claim or int(claim.group(1)) != len(ids):
        raise SystemExit(f'docs/test-cases.md header count does not match --list ({len(ids)})')
    return len(ids)


def main():
    p = argparse.ArgumentParser()
    p.add_argument('archive', type=Path)
    p.add_argument('--jobs', type=int, default=2)
    p.add_argument('--out-dir',type=Path,default=ROOT/'tests/reproduction')
    a = p.parse_args()
    archive = a.archive.resolve()
    out = a.out_dir.resolve()
    out.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='feather-clean-') as temp:
        directory = Path(temp)
        with zipfile.ZipFile(archive) as z:
            for name in z.namelist():
                target = (directory / name).resolve()
                if not target.is_relative_to(directory.resolve()):
                    raise ValueError('Unsafe archive member')
            z.extractall(directory)
        roots = list(directory.iterdir())
        if len(roots) != 1 or not roots[0].is_dir():
            raise ValueError('Expected one submission directory')
        project = roots[0]
        check_freshest(project)
        docs_count = check_docs(project)
        subprocess.run(['python3','scripts/verify_results.py'],cwd=project,check=True)
        print('Manifest, current inputs, documentation and bundled evidence verified',flush=True)
        shutil.rmtree(project / 'build')
        commands = [['python3', 'scripts/build.py'], ['python3', 'scripts/test.py','--jobs',str(a.jobs)],
                    ['python3', 'src/game/check_mgba.py'], ['python3', 'scripts/verify_results.py']]
        for index, command in enumerate(commands):
            result = subprocess.run(command, cwd=project, capture_output=True, text=True)
            (out / f'step-{index+1}.log').write_text(result.stdout + result.stderr, encoding='utf-8')
            print(' '.join(command), result.returncode, flush=True)
            if result.returncode:
                raise SystemExit(result.stdout + result.stderr)
        comparisons = {n: {'original': sha(ROOT / n), 'clean': sha(project / n)}
                       for n in ['build/kernel.elf', 'build/feather.gba', 'build/music.pcm', 'build/effects.pcm']}
        (out / 'hash-comparison.json').write_text(json.dumps(comparisons, indent=2) + '\n', encoding='utf-8')
        if any(v['original'] != v['clean'] for v in comparisons.values()):
            raise RuntimeError('Rebuild is not byte-identical; see tests/reproduction/hash-comparison.json')
        shutil.copy2(project / 'tests/results/results.json', out / 'results.json')
        shutil.copy2(project / 'tests/results/serial.log', out / 'serial.log')
        data = {'status': 'PASS',
                'method': 'fresh temporary directory; prebuilt build/ removed before build',
                'commands': commands,
                'docs_count': docs_count,
                'archive_sha256':sha(archive),
                'archive_freshness': 'manifest and extracted contents checked against all current inputs',
                'checked_at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
                'reproducible_sha256': comparisons}
        (out / 'summary.json').write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        count = len(json.loads((project / 'tests/results/results.json').read_text(encoding='utf-8')))
        print(f'PASS: clean source rebuild, {count} QEMU cases, {docs_count} documented IDs, mGBA, '
              'byte-identical kernel/ROM/PCM')


if __name__ == '__main__':
    main()
