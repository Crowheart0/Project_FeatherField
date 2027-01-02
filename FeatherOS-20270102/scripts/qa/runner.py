"""Independent, resumable supplementary tests. A partial observation is not a PASS."""
from pathlib import Path
from datetime import datetime, timezone
import argparse, concurrent.futures, hashlib, importlib, json, os, re, subprocess, sys, time, traceback
from run import ROOT
from build_stamp import artifacts, current, test_inputs
HERE=Path(__file__).resolve().parent
CAT=json.loads((HERE/'catalog.json').read_text(encoding='utf8'))
OUTPUT=ROOT/'build/qa'
REPORT=ROOT/'tests/candidates'
MODULES={'longchecks':(34,),'music':(35,),'journey':(26,), 'disk':(1,2,3,4,5),
         'device':(6,7,15,28,29,30,32,33,36,37),'release':(12,39,40),'layout':(38,)}

def module(n):
    return next((name for name,ids in MODULES.items() if n in ids),'guest')

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def single_dir(cid):
    """An individual rerun owns its recordings, JSON and logs, even on failure."""
    dest=ROOT/'tests/single'/cid/datetime.now(timezone.utc).strftime('run-%Y%m%d-%H%M%S-%f')
    dest.mkdir(parents=True,exist_ok=False)
    print('Single-case output:',dest.relative_to(ROOT),flush=True)
    return dest

def input_stamp(files):
    # A helper can change the observations without changing a single ROM byte.
    files=set(files)|{HERE/'runner.py',ROOT/'scripts/build_stamp.py'}
    return dict(build=artifacts(ROOT),
                code={p.relative_to(ROOT).as_posix():digest(p) for p in sorted(files)},
                base=hashlib.sha256(json.dumps(test_inputs(ROOT),sort_keys=True).encode()).hexdigest())

def stamp(n):
    files=[Path(__file__),HERE/(module(n)+'.py'),HERE/'catalog.json']
    if n in (30,37) or module(n)=='device':files+=[HERE/'disk.py']
    if module(n)=='guest':files+=[HERE/'guest.c',HERE/'camera_checks.h']
    if n in (13,19,27,38):files+=[HERE/'layout.py',HERE/'layout.c']
    if n in (30,37):files+=[HERE/'window.py']
    if n==35:files+=[HERE/'longchecks.py']
    if n in (12,39,40):files+=[ROOT/'scripts/verify_results.py']
    if n==40:files+=[ROOT/'scripts/package.py',ROOT/'scripts/check_reproduction.py',
                     ROOT/'src/game/check_mgba.py',ROOT/'scripts/verify_demo.py']
    if n==40:
        files.extend(p for p in [ROOT/'docs/demo-evidence.json',ROOT/'demo.mp4'] if p.is_file())
    return input_stamp(files)

def write(path,data):
    temp=path.with_suffix('.tmp')
    temp.write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n',encoding='utf8')
    temp.replace(path)

def run(cid,resume=False,single=None):
    n=int(cid[1:])
    folder=OUTPUT/cid if single is None else single/'evidence'
    folder.mkdir(parents=True,exist_ok=True)
    path=(REPORT if single is None else single)/(cid+'.json')
    initial=stamp(n)
    if resume and path.exists():
        old=json.loads(path.read_text())
        if old['status']=='PASS' and old.get('stamp')==initial:return old
    t=time.monotonic()
    row=dict(id=cid,purpose=CAT[cid][0],expected=CAT[cid][1],command='python3 scripts/test.py --case '+cid,
             stamp=initial,environment='QEMU ARM / FeatherOS' if n not in (12,38,39,40) else 'Linux / '+module(n))
    try:
        m=importlib.import_module('qa.'+module(n))
        result=m.check(n,folder) if module(n)=='guest' else getattr(m,'q'+str(n))(folder)
        if not result:raise AssertionError('empty observation')
        if stamp(n)!=initial:raise AssertionError('inputs changed while testing')
        row.update(status=result.pop('_status','PASS'),actual=result)
    except Exception as exc:
        row.update(status='FAIL',actual={'exception':str(exc)[:700],'trace':traceback.format_exc()[-1600:]})
    row.update(seconds=round(time.monotonic()-t,2))
    write(path,row)
    print(cid,row['status'],str(row['actual'])[:190],flush=True)
    return row

def summary():
    rows=[]
    for cid in CAT:
        path=REPORT/(cid+'.json')
        if not path.exists():continue
        item=json.loads(path.read_text())
        if item.get('stamp')!=stamp(int(cid[1:])):raise RuntimeError('stale: '+cid)
        rows.append(item)
    write(REPORT/'results.json',rows)
    counts={k:sum(r['status']==k for r in rows) for k in ['PASS','FAIL','PARTIAL','BLOCKED']}
    print(counts,'missing',len(CAT)-len(rows))
    lines=['# Q01–Q40 补充测试实测表','',f"通过 {counts['PASS']} 项，失败 {counts['FAIL']} 项，部分验证 {counts['PARTIAL']} 项，受阻 {counts['BLOCKED']} 项，未执行 {len(CAT)-len(rows)} 项。",'','运行全组用 `python3 scripts/test.py --candidates`。每项链接包含完整实测值及版本摘要。','',
           '| 编号 | 结果 | 测试目的与步骤 | 预期 | 实测摘要 | 单项命令 |','|---|---|---|---|---|---|']
    for r in rows:
        cid=r['id']
        desc=r['actual'].get('summary') or str(r['actual'])[:180]
        cells=[f'[{cid}]({cid}.json)',r['status'],r['purpose'],r['expected'],desc,'`'+r['command']+'`']
        lines.append('| '+' | '.join(str(v).replace('|','&#124;').replace('\n',' ') for v in cells)+' |')
    (REPORT/'results.md').write_text('\n'.join(lines)+'\n',encoding='utf8')
    return int(counts['PASS']!=len(CAT))

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--candidates',action='store_true')
    p.add_argument('--case',choices=CAT)
    p.add_argument('--jobs',type=int,default=2)
    p.add_argument('--resume',action='store_true')
    p.add_argument('--list',action='store_true')
    p.add_argument('--summary',action='store_true')
    a=p.parse_args()
    if a.list:print('\n'.join(CAT));return 0
    if not __debug__:p.error('assertions required')
    if not a.case:REPORT.mkdir(parents=True,exist_ok=True)
    if not current(ROOT):subprocess.run([sys.executable,'scripts/build.py'],cwd=ROOT,check=True)
    if a.summary:return summary()
    if a.case:return int(run(a.case,single=single_dir(a.case))['status']!='PASS')
    with concurrent.futures.ThreadPoolExecutor(max_workers=max(1,a.jobs)) as pool:
        list(pool.map(lambda cid:run(cid,a.resume),[k for k in CAT if k not in ('Q39','Q40')]))
    for cid in ['Q39','Q40']:run(cid,a.resume)
    return summary()
