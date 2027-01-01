#!/usr/bin/env python3
"""Verify original project files after cloning. Never change files or save data."""
from pathlib import Path
import argparse,hashlib,json,os,sys
here=Path(__file__).resolve().parent
parser=argparse.ArgumentParser()
parser.add_argument('--restore-dirs',action='store_true',help='Recreate empty directories omitted by Git')
args=parser.parse_args()
root=here.parent
manifest=json.loads((here/'original.json').read_text(encoding='utf-8'))
def safe(rel):
    candidate=root/rel
    if not candidate.parent.resolve().is_relative_to(root) or '..' in Path(rel).parts:
        raise SystemExit('Unsafe path in manifest')
    return candidate
failures=[]
rawlinks=0
for name,expected in manifest['files'].items():
    file=safe(name)
    try:
        if file.is_symlink():
            if 'link' not in expected:raise ValueError('unexpected symlink')
            data=os.readlink(file).encode('utf-8')
            actual=hashlib.sha256(data).hexdigest()
        else:
            if 'link' in expected:rawlinks+=1
            with file.open('rb') as f:
                h=hashlib.sha256()
                while buf:=f.read(1024*1024):h.update(buf)
                actual=h.hexdigest()
        if actual!=expected['sha256']:
            raise ValueError('has changed' + (' (try git lfs pull)' if name=='saves.bin' else ''))
    except (OSError,ValueError) as exc:
        failures.append(name+': '+str(exc))
missing=[]
for name in manifest['directories']:
    d=safe(name)
    if args.restore_dirs and not d.exists(): d.mkdir(parents=True,exist_ok=True)
    if not d.is_dir():missing.append(name)
print('Original files and symlinks',len(manifest['files']),'mismatches',len(failures),
      'Windows text symlinks',rawlinks,'missing directories',len(missing))
for msg in failures: print(msg)
if missing: print('Git omits empty directories. Run with --restore-dirs to create them.')
if rawlinks: print('For native Linux symlinks, clone under Linux with core.symlinks=true.')
sys.exit(bool(failures or (args.restore_dirs and missing)))
