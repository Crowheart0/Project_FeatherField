"""Opt-in repair regressions. Run outside the 299-case accounting, one at a time."""
import argparse,hashlib,json,os,subprocess,sys,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'scripts'))
from build_stamp import current,artifacts
CASES={
 'FIX-01':('safety','F9、存档摘要、F10、约拍到期'),
 'FIX-02':('slot_matrix','四槽按住 Enter 恢复、再次确认、重启核对'),
 'FIX-03':('fault_recovery','测试内核停机、队满、恢复与故障标记'),
 'FIX-04':('launch_edges','启动器别名锁、磁盘长度、退出重用'),
 'FIX-05':('profile_edges','静音、举镜、委托提醒、异地计划'),
 'FIX-06':('early_lookout','先盖章、重启、优惠只用一次'),
 'FIX-07':('land_checks','陆地判定、24 封信、费用、渲染'),
 'FIX-08':('sea_edges','海照身份、脚步、辅助、航线目标、快门'),
 'FIX-09':('flight_album','辽宁停栖和飞行首领判定'),
 'FIX-10':('system_edges','内存、实时压力与 SP804 回绕'),
 'FIX-11':('clip_guard','演示缺失、证据不符与文件损坏拒绝'),
 'FIX-12':('isolation','单项和整组证据隔离、五次依赖扰动')
}
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--list',action='store_true')
    p.add_argument('--case',choices=CASES)
    p.add_argument('--out',type=Path)
    a=p.parse_args()
    if a.list:
        for cid,(_,desc) in CASES.items():print(cid,desc)
        return 0
    if not __debug__ or not current(ROOT) or not (ROOT/'build/photo_layout.h').exists():
        p.error('请先在独立工作区用 scripts/build.py 完整构建，保留中间文件，启用断言')
    if not a.out or a.out.resolve().is_relative_to(ROOT):p.error('请通过 --out 指定工程外的新目录')
    out=a.out.resolve();out.mkdir(exist_ok=False,parents=True)
    env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1',PYTHONUNBUFFERED='1')
    data=dict(artifacts=artifacts(ROOT),checks={})
    for cid,(module,title) in CASES.items():
        if a.case and cid!=a.case:continue
        start=time.monotonic()
        script='scripts/qa/'+module+'.py'
        dest=out/cid
        cmd=[sys.executable,'-B',script]+(['--out'] if module=='system_edges' else [])+[str(dest)]
        log=out/(cid+'.log')
        with log.open('x') as f:
            status=subprocess.run(cmd,cwd=ROOT,env=env,stdout=f,stderr=subprocess.STDOUT).returncode
            if status==0 and module=='profile_edges':
                status=subprocess.run([sys.executable,'-B','scripts/qa/contrast.py',str(dest),str(out/'contrast')],
                    cwd=ROOT,env=env,stdout=f,stderr=subprocess.STDOUT).returncode
        row=dict(title=title,status='PASS' if status==0 else 'FAIL',command=cmd,seconds=round(time.monotonic()-start,2),
                 log=log.name,log_sha256=hashlib.sha256(log.read_bytes()).hexdigest())
        data['checks'][cid]=row
        data['unchanged']=current(ROOT) and artifacts(ROOT)==data['artifacts']
        (out/'summary.json').write_text(json.dumps(data,indent=2,ensure_ascii=False))
        print(cid,row['status'],title,row['seconds'],flush=True)
        if not data['unchanged']:raise SystemExit('构建发生变化，已停止')
    return int(any(r['status']!='PASS' for r in data['checks'].values()))
if __name__=='__main__':sys.exit(main())
