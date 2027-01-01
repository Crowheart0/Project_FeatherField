import ast
from pathlib import Path

p = Path("scripts/test.py")
t = p.read_text(encoding="utf-8")

# imports
t = t.replace("import argparse, array, datetime, json, math, sys, time, wave",
              "import argparse, array, datetime, json, math, subprocess, sys, time, wave", 1)

helper = '''def run_each_case(output, ids):
    """Unified entry: run every case in its own QEMU process and merge the records."""
    out = (ROOT / output).resolve()
    out.mkdir(parents=True, exist_ok=True)
    results = []
    for cid in ids:
        sub = out / ("case-" + cid)
        sub.mkdir(parents=True, exist_ok=True)
        try:
            subprocess.run([sys.executable, str(ROOT / 'scripts' / 'test.py'),
                            '--case', cid, '--output', str(sub)],
                           cwd=str(ROOT), capture_output=True, text=True, timeout=900)
            rows = json.loads((sub / 'results.json').read_text())
        except Exception as exc:
            rows = [dict(id=cid, status='FAIL',
                         command=f'python3 scripts/test.py --case {cid}',
                         expected='case runs in its own QEMU session',
                         actual=str(exc)[:200])]
        results.extend(rows)
        print(cid, rows[0]['status'] if rows else 'FAIL', flush=True)
    return summarize(out, results)


'''
t = t.replace("def main():\n", helper + "def main():\n", 1)

anchor = "    out=(ROOT/output).resolve();out.mkdir(parents=True,exist_ok=True);results=[]\n"
assert anchor in t
t = t.replace(anchor, anchor + "    if not a.case:return run_each_case(a.output,CORE+HARDWARE)\n", 1)

ast.parse(t)
p.write_text(t, encoding="utf-8")
print("per-case unified entry installed")
