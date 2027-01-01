#!/usr/bin/env python3
"""Extract a submission to fresh Linux storage, discard binaries, rebuild and retest."""
import argparse, hashlib, json, shutil, subprocess, tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def main():
    p=argparse.ArgumentParser();p.add_argument('archive',type=Path);a=p.parse_args()
    import zipfile
    out=ROOT/'tests/reproduction';out.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='feather-clean-') as temp:
        directory=Path(temp)
        with zipfile.ZipFile(a.archive.resolve()) as z:
            for name in z.namelist():
                target=(directory/name).resolve()
                if not target.is_relative_to(directory.resolve()):raise ValueError('Unsafe archive member')
            z.extractall(directory)
        roots=list(directory.iterdir())
        if len(roots)!=1 or not roots[0].is_dir():raise ValueError('Expected one submission directory')
        project=roots[0];shutil.rmtree(project/'build')
        commands=[['python3','scripts/build.py'],['python3','scripts/test.py'],['python3','src/game/check_mgba.py']]
        for index,command in enumerate(commands):
            result=subprocess.run(command,cwd=project,capture_output=True,text=True)
            (out/f'step-{index+1}.log').write_text(result.stdout+result.stderr)
            print(' '.join(command),result.returncode,flush=True)
            if result.returncode:raise SystemExit(result.stdout+result.stderr)
        comparisons={n:{'original':sha(ROOT/n),'clean':sha(project/n)} for n in ['build/kernel.elf','build/feather.gba','build/music.pcm']}
        (out/'hash-comparison.json').write_text(json.dumps(comparisons,indent=2)+'\n')
        if any(v['original']!=v['clean'] for v in comparisons.values()):raise RuntimeError('Rebuild is not byte-identical; see tests/reproduction/hash-comparison.json')
        shutil.copy2(project/'tests/results/results.json',out/'results.json')
        shutil.copy2(project/'tests/results/serial.log',out/'serial.log')
        data={'status':'PASS','method':'fresh temporary directory; prebuilt build/ removed before build',
              'commands':commands,'reproducible_sha256':comparisons}
        (out/'summary.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
        count=len(json.loads((project/'tests/results/results.json').read_text()))
        print(f'PASS: clean source rebuild, {count} QEMU cases, mGBA, byte-identical kernel/ROM/PCM')
if __name__=='__main__':main()
