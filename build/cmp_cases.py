import re
from pathlib import Path

t = Path("scripts/test.py").read_text(encoding="utf-8")
core = re.search(r"CORE=\[(.*?)\]", t, re.S).group(1)
hard = re.search(r"HARDWARE=\[(.*?)\]", t, re.S).group(1)
ids = re.findall(r"'([A-Z]+-\d+)'", core) + re.findall(r"'([A-Z]+-\d+)'", hard)
doc = Path("docs/test-cases.md").read_text(encoding="utf-8")
rows = re.findall(r"^\| ([A-Z]+-\d+) ", doc, re.M)
print("total", len(ids), "unique", len(set(ids)), "doc rows", len(rows))
print("missing in doc:", [i for i in ids if i not in rows])
print("extra in doc:", [r for r in rows if r not in ids])
print("order ok:", ids == [r for r in rows if r in ids])
