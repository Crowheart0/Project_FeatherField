import ast
from pathlib import Path

p = Path("scripts/test.py")
lines = p.read_text(encoding="utf-8").splitlines()
assert lines[679].strip().startswith("if a.case is None:"), lines[679]
assert "test_save_repeat" in lines[680], lines[680]

block = [
    '        if a.case is None:                     # self-contained cases, each in its own process',
    '            import subprocess',
    '            for cid in ("SAVE-04","SOAK-01","AUDIO-03"):',
    '                sub=out/("case-"+cid);sub.mkdir(parents=True,exist_ok=True)',
    '                subprocess.run([sys.executable,str(ROOT/"scripts"/"test.py"),"--case",cid,"--output",str(sub)],cwd=str(ROOT),capture_output=True,text=True)',
    '                try:rows=json.loads((sub/"results.json").read_text())',
    '                except Exception:rows=[dict(id=cid,status="FAIL",command=f"python3 scripts/test.py --case {cid}",expected="case runs in its own QEMU session",actual="no results produced")]',
    '                known={x["id"] for x in results}',
    '                for r in rows:',
    '                    if r["id"] not in known:results.append(r)',
]
lines[679:683] = block
text = "\n".join(lines) + "\n"
ast.parse(text)
p.write_text(text, encoding="utf-8")
print("subprocess mode installed, lines", len(lines))
