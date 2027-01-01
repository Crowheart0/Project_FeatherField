import re
from pathlib import Path

ids = """CPU-01 CPU-02 CPU-03 CPU-04 CPU-05 CPU-06 CPU-07 CPU-08 BUS-01 BUS-02 BUS-03 DMA-01 DMA-02 DMA-03
SCHED-01 SCHED-02 QUEUE-01 SNAP-01 SNAP-02 GAME-01 BOOT-01 GBA-01 GBA-02 INPUT-01 INPUT-02 AUDIO-01 SNAP-03
AUDIO-02 DISPLAY-01 STRATEGY-01 FOCUS-01 FOCUS-02 FOCUS-03 FOCUS-04 HAPPY-01 TRACK-01 ASSIGN-01 FLIGHT-01
MAP-01 GUIDE-01 SAVE-01 SAVE-02 ASSIST-01 REGION-AUDIO-01""".split()

docs = Path("docs/test-cases.md").read_text(encoding="utf-8")
results = Path("tests/results/results.md").read_text(encoding="utf-8")

missing_docs = [i for i in ids if i not in docs]
missing_res = [i for i in ids if not re.search(r"\|\s*" + re.escape(i) + r"\s*\|", results)]
print("docs missing:", missing_docs)
print("results missing:", missing_res)
print("docs rows:", len(re.findall(r"^\|\s*[A-Z]+-[0-9]+\s*\|", docs, re.M)))
print("results rows:", len(re.findall(r"^\|\s*[A-Z]+-[0-9]+\s*\|", results, re.M)))
print("doc headings:", re.findall(r"^#{2,3} .*", docs, re.M)[:5])
