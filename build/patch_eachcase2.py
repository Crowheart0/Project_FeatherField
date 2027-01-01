import ast
from pathlib import Path

p = Path("scripts/test.py")
t = p.read_text(encoding="utf-8")

start = t.index("def run_each_case(output, ids):")
end = t.index("def main():", start)
new = '''def run_each_case(output, ids):
    """Unified entry: run every case in its own QEMU process and merge the records."""
    out = (ROOT / output).resolve()
    out.mkdir(parents=True, exist_ok=True)
    results = []
    for cid in ids:
        sub = out / ("case-" + cid)
        sub.mkdir(parents=True, exist_ok=True)
        tail = ''
        try:
            proc = subprocess.run([sys.executable, str(ROOT / 'scripts' / 'test.py'),
                                   '--case', cid, '--output', str(sub)],
                                  cwd=str(ROOT), capture_output=True, text=True, timeout=900)
            tail = (proc.stdout + proc.stderr).strip().splitlines()
            tail = tail[-1] if tail else ''
            rows = json.loads((sub / 'results.json').read_text())
        except Exception as exc:
            rows = [dict(id=cid, status='FAIL',
                         command=f'python3 scripts/test.py --case {cid}',
                         expected='case runs in its own QEMU session',
                         actual=f'{exc}; last output: {tail}'[:240])]
        results.extend(rows)
        print(cid, rows[0]['status'] if rows else 'FAIL', flush=True)
        # a crashed child can leave a QEMU behind; reap it before the next case
        subprocess.run(['pkill', '-f', 'qemu-system-arm'], capture_output=True)
        time.sleep(1.0)
    return summarize(out, results)


'''
t = t[:start] + new + t[end:]
ast.parse(t)
p.write_text(t, encoding="utf-8")
print("run_each_case hardened")
