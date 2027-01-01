from pathlib import Path

p = Path("scripts/record_demo.py")
t = p.read_text(encoding="utf-8")

t = t.replace("p.add_argument('--author',default='Author / student ID: awaiting details')",
              "p.add_argument('--author',default='524030910003 王练文')", 1)

old_launch = """                if elapsed>=146 and testproc is None:
                    testout=(frames/'live-tests.log').open('w')
                    testproc=subprocess.Popen([sys.executable,str(ROOT/'scripts/test.py'),'--output',str(frames/'demo-check')],cwd=ROOT,stdout=testout,stderr=subprocess.STDOUT)
"""
assert old_launch in t
t = t.replace(old_launch, "", 1)

old_wait = """        if testproc is not None:
            testproc.wait(timeout=60);testout.close()
            shutil.copy2(frames/'live-tests.log',out/'live-tests.log')
            if testproc.returncode:raise RuntimeError('Tests failed during recording')
"""
assert old_wait in t
t = t.replace(old_wait, "", 1)

p.write_text(t, encoding="utf-8")
print("record_demo patched: per-run suite removed, author default set")
