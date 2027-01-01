import re
from pathlib import Path

res = Path("tests/results/results.md").read_text(encoding="utf-8")
rows = re.findall(r"^\| ([A-Z]+-\d+) \| (\w+) \|", res, re.M)
print("results rows", len(rows))
bad = [r for r in rows if r[1] != "PASS"]
print("non-pass:", bad[:6])

doc = Path("docs/test-cases.md").read_text(encoding="utf-8")
doc_rows = re.findall(r"^\| ([A-Z]+-\d+) ", doc, re.M)
print("doc rows", len(doc_rows))
print("in results not in doc:", [i for i, _ in rows if i not in doc_rows])
print("in doc not in results:", [i for i in doc_rows if i not in [r[0] for r in rows]])
print("doc count words:", re.findall(r"统一入口登记 (\d+) 项", doc))
print("41 项 mention:", "41 项" in doc)
