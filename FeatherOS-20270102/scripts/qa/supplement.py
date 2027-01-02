"""Opt-in supplements to verify_all. Each run receives a separate directory.
Never infer a curriculum PASS from these checks or re-use an earlier run.
"""
from pathlib import Path
import datetime,hashlib,json,platform,subprocess,sys
from build_stamp import current, artifacts, inputs
ROOT=Path(__file__).resolve().parents[2]
CAT={}
def add(cid,title,script,*args):
    if cid in CAT:raise ValueError('Duplicate extra '+cid)
    CAT[cid]=(title,script,*args)
for i in range(1,13):
    cid=f'FIX-{i:02}'
    add(cid,'既有修复专项，按用途见 stability.py --list','stability','--out','{out}','--case',cid)
for i,what in enumerate(['卡带地址与余量','互斥缓存切换','本站缺项','目标高度与时段','最近与最佳记录'],1):
    cid=f'CART-{i:02}'
    add(cid,'宿主核对 · '+what,'game_polish',cid)
for i in range(1,5):
    cid=f'FX-{i:02}'
    add(cid,'ARM 诊断 · 效果与波形','fx_probe','{out}','--case',cid)
for name,what in [('retry','恢复再次中断'),('publish','备份半写与成功提交'),('legacy','早期存档'),('guards','损坏和错槽')]:
    add('F8-'+name.upper(),'QEMU · '+what,'rollback','--out','{out}','--case',name)
for name in ('T01','T03','T04'):
    add('BANK-'+name,'QEMU · v2、主槽、备份区','bank_guard','--out','{out}','--case',name)
for name in 'T08 T09 T10 T12 T13 T28 T29 T58 T59 T65 T71 T100'.split():
    add('FIELD-'+name,'宿主 · 委托、调查与摄影','field_matrix',name)
for name in 'T61 T65 T67 T68 T71 T78 T79 T81 T82 T83'.split():
    add('WORLD-'+name,'ARM 诊断 · 海鸟抽样' if name=='T67' else '宿主 · 规则或渲染','world_matrix',name)
for name in ('control','natural','wrap','wrap-dma'):
    add('CLOCK-'+name.upper(),'ARM 诊断 · 扫描相位','clock_edges','--out','{out}','--case',name)
add('CLOCK-SNAP','ARM 诊断 · 跨回绕恢复','clock_snapshot','--out','{out}')
add('VISION','宿主 · 字形与模拟色觉，实机帧参数另见说明','vision','{out}')
add('NOTES','宿主 · 随行手记和 ROM 对齐','station_catalog')
add('SUMMARY-GUARDS','需已有 245、10、4 和 Q01 至 Q38，隔离副本','summary_guards','{out}')
add('HUD-600','QEMU · 监视开关各十分钟','hud_soak','{out}','--seconds','600')
add('ENDURANCE','QEMU · 两小时实时时钟＋重启','endurance','{out}','--seconds','7200')

def run(cid,base):
    if not __debug__ or not current(ROOT):raise SystemExit('请使用启用断言的 Python，在完整构建后运行')
    if cid not in CAT:raise SystemExit('未知专项 '+cid+'，请先查看 --extra-list')
    output=base.resolve()
    if output.is_relative_to(ROOT):raise SystemExit('专项结果应在工程目录外新建，避免污染提交物')
    output.mkdir(exist_ok=False,parents=True)
    title,script,*args=CAT[cid]
    cmd=[sys.executable,'-B',f'scripts/qa/{script}.py',*[s.replace('{out}',str(output/'proof')) for s in args]]
    def hashes():
        scripts={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest()
                 for p in sorted((ROOT/'scripts').rglob('*')) if p.is_file() and p.suffix in ('.py','.c','.h','.js')}
        return {'artifacts':artifacts(ROOT),'scripts':scripts,'source':inputs(ROOT),
            'qemu':subprocess.check_output(['qemu-system-arm','--version'],text=True).splitlines()[0]}
    stamp=hashes()
    record=dict(id=cid,purpose=title,command=cmd,started=datetime.datetime.now(datetime.timezone.utc).isoformat(),
                expected='独立脚本完整运行且全部断言成立，输入与构建不变',platform=platform.platform(),stamp=stamp)
    with (output/'run.log').open('x',encoding='utf8') as log:
        p=subprocess.run(cmd,cwd=ROOT,stdout=log,stderr=subprocess.STDOUT)
    code=p.returncode
    record.update(exit_code=code,unchanged=stamp==hashes() and current(ROOT),
                  log_sha256=hashlib.sha256((output/'run.log').read_bytes()).hexdigest())
    record['status']='PASS' if code==0 and record['unchanged'] else 'FAIL'
    (output/'result.json').write_text(json.dumps(record,indent=2,ensure_ascii=False)+'\n')
    print(cid,record['status'],output/'result.json')
    return int(record['status']!='PASS')
