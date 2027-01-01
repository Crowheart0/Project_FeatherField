#!/bin/bash
cd /mnt/d/files/OS/final/524030910003_王练文_Project/524030910003_王练文_Project || exit 1
python3 - <<'PY'
import json, zipfile
z = zipfile.ZipFile("dist/524030910003_王练文_Project.zip")
names = z.namelist()
print("files", len(names))
print("demand.txt present:", any(n.endswith("demand.txt") for n in names))
print("demo.mp4 present:", any(n.endswith("demo.mp4") for n in names))
print("SHA256SUMS:", any(n.endswith("SHA256SUMS.json") for n in names))
readme = z.read(next(n for n in names if n.endswith("README.md"))).decode()
print("readme has new demo section:", "录制演示与打包" in readme)
print("readme stale video note:", "还需要补充演示视频" in readme)
res = json.loads(z.read(next(n for n in names if n.endswith("results.json"))))
print("results", len(res), "all pass", all(r["status"] == "PASS" for r in res))
PY
ls -l demo.mp4 dist/*.zip
