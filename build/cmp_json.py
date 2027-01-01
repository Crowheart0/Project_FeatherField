import json, collections
from pathlib import Path

res = json.loads(Path("tests/results/results.json").read_text(encoding="utf-8"))
ids = [r["id"] for r in res]
dup = [k for k, v in collections.Counter(ids).items() if v > 1]
print("entries", len(ids), "unique", len(set(ids)), "dups", dup)
print("statuses", collections.Counter(r["status"] for r in res))
print("non-case rows", [i for i in ids if "-" not in i][:5])
