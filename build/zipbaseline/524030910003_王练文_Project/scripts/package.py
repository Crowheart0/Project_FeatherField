#!/usr/bin/env python3
"""Package a reviewable submission without temporary files or generated frame dumps."""
import argparse, hashlib, json, re, zipfile
from pathlib import Path
from test import CORE, HARDWARE
ROOT=Path(__file__).resolve().parents[1]
def main():
    p=argparse.ArgumentParser();p.add_argument('--student-id',default='待填写学号');p.add_argument('--name',default='待填写姓名')
    p.add_argument('--include-video',action='store_true',help='Only include an already approved demo; never records a video')
    a=p.parse_args()
    for value in [a.student_id,a.name]:
        if not value or re.search(r'[\\/:*?"<>|\x00-\x1f]',value):p.error('姓名学号不能包含路径或文件名特殊字符')
    required=['README.md','report.md','build/kernel.elf','build/feather.gba','tests/results/results.json']
    if a.include_video:required.append('demo.mp4')
    for name in required:
        if not (ROOT/name).is_file():raise SystemExit('Missing required artifact: '+name)
    tests=json.loads((ROOT/'tests/results/results.json').read_text())
    if len(tests)!=len(CORE+HARDWARE) or {t['id'] for t in tests}!=set(CORE+HARDWARE) or any(t['status']!='PASS' for t in tests):
        raise SystemExit('The complete '+str(len(CORE+HARDWARE))+'-case QEMU test suite must pass before packaging')
    files=[]
    for folder in ['src','scripts','resources','docs','tests']:
        for path in (ROOT/folder).rglob('*'):
            relative=path.relative_to(ROOT)
            if not path.is_file() or '__pycache__' in path.parts or path.suffix=='.pyc':continue
            if str(relative).replace('\\','/').startswith('tests/single/'):continue
            if not a.include_video and str(relative).replace('\\','/').startswith('tests/demo/'):continue
            files.append(path)
    files += [ROOT/n for n in ['README.md','report.md','demand.txt','Makefile','build/kernel.elf','build/kernel.bin','build/feather.gba','build/music.pcm']]
    if a.include_video:files.append(ROOT/'demo.mp4')
    files=sorted(set(files));stem=f'{a.student_id}_{a.name}_Project';out=ROOT/'dist';out.mkdir(exist_ok=True)
    target=out/(stem+'.zip')
    manifest={str(f.relative_to(ROOT)).replace('\\','/'):hashlib.sha256(f.read_bytes()).hexdigest() for f in files}
    with zipfile.ZipFile(target,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for f in files:z.write(f,stem+'/'+str(f.relative_to(ROOT)).replace('\\','/'))
        z.writestr(stem+'/SHA256SUMS.json',json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
    with zipfile.ZipFile(target) as z:
        bad=z.testzip()
        if bad:raise RuntimeError('ZIP integrity failed: '+bad)
    print(f'Created {target} ({target.stat().st_size:,} bytes, {len(files)} files)')
    if not a.include_video:print('Video deferred by user: this development package intentionally excludes all demo recordings.')
    if '待填写' in stem:print('Identity is pending: fill report and video author, then repackage before submission.')
if __name__=='__main__':main()
