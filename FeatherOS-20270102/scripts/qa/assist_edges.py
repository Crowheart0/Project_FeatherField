"""从独立的已构建项目目录运行。只在临时目录注入定向测试，输出为串口观察值。"""
from pathlib import Path
import sys,shutil,tempfile,subprocess
root=Path.cwd()
dest=Path(sys.argv[1]).resolve()
if dest.exists():raise FileExistsError(dest)
with tempfile.TemporaryDirectory() as folder:
 p=Path(folder)
 for sub in ('src','scripts','tests','build'):
  for f in (root/sub).rglob('*'):
   if not f.is_file():continue
   r=f.relative_to(root)
   if sub=='tests' and len(r.parts)>2:continue
   if sub=='build' and len(r.parts)>2 and r.parts[1]!='game_assets':continue
   if f.suffix in ('.sav','.ram','.pyc','.log','.ppm'):continue
   if str(r)=='scripts/qa/story_guest.c':continue
   (p/r).parent.mkdir(parents=True,exist_ok=True)
   shutil.copyfile(f,p/r)
 shutil.copyfile(Path(__file__).with_name('assist_edges.c'),p/'scripts/qa/story_guest.c')
 inner="import sys;sys.path.insert(0,'scripts');from qa.guest import session;print(session('scripts/qa/story_guest.c'))"
 log=subprocess.check_output(['/usr/bin/python3','-B','-c',inner],cwd=p,text=True)
 dest.write_text(log)
 print('\n'.join(x for x in log.splitlines() if x.startswith(('EXTRA ','OBS '))))
 assert log.count('EXTRA ')==2 and all(' PASS ' in x for x in log.splitlines() if x.startswith('EXTRA ')) and 'SELFTEST failures=0' in log
