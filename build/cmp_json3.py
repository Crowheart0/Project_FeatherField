import json, re
from pathlib import Path

pat = re.compile(r"^\| ([A-Z][A-Z0-9-]*-\d+) \|", re.M)
res = json.loads(Path("tests/results/results.json").read_text(encoding="utf-8"))
md = Path("tests/results/results.md").read_text(encoding="utf-8")
doc = Path("docs/test-cases.md").read_text(encoding="utf-8")
ids_json = [r["id"] for r in res]
ids_md = pat.findall(md)
ids_doc = pat.findall(doc)
print("json", len(ids_json), "md", len(ids_md), "doc", len(ids_doc))
print("json-not-doc", [i for i in ids_json if i not in ids_doc])
print("doc-not-json", [i for i in ids_doc if i not in ids_json])
print("md-not-json", [i for i in ids_md if i not in ids_json])
