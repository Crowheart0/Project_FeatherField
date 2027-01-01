#!/bin/bash
cd /mnt/d/files/OS/final/524030910003_王练文_Project/524030910003_王练文_Project
echo "== list count"; python3 scripts/test.py --list | wc -l
echo "== catalogs"; python3 - <<'PY'
import json
from pathlib import Path
for n in ['case_catalog.json','storage_cases.json','game_extensions.json']:
    d=json.load(open('tests/'+n))
    print(n,len(d),list(d)[:5],list(d)[-5:])
PY
echo "== results dirs"; ls tests/results | head -30; echo; ls tests/results | wc -l
echo "== single dirs"; ls tests/single 2>/dev/null | head -20
echo "== docs counts"; grep -rn "1[0-9][0-9] 项\|[0-9][0-9] 项\|case_catalog\|test-cases" README.md report.md docs/test-cases.md 2>/dev/null | head -30
echo "== sizes"; ls -la build/kernel.elf build/feather.gba dist 2>/dev/null
echo "== notes"; tail -30 findings.md; echo ----; tail -20 progress.md; echo ----; tail -20 task_plan.md
echo "== recent src mtime"; find src scripts tests -newer README.md -type f 2>/dev/null | head -30
