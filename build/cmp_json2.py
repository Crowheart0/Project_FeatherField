import json, re
from pathlib import Path

res = json.loads(Path("tests/results/results.json").read_text(encoding="utf-8"))
md = Path("tests/results/results.md").read_text(encoding="utf-8")
doc_ids = re.findall(r"^\| ([A-Z]+-\d+) \|", md, re.M)
json_ids = [r["id"] for r in res]
print("json", len(json_ids), "md", len(doc_ids))
print("json-not-md", [i for i in json_ids if i not in doc_ids])
print("md-not-json", [i for i in doc_ids if i not in json_ids])
