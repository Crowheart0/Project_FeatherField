from pathlib import Path
import re

p = Path("scripts/test.py")
src = p.read_text(encoding="utf-8")

calls = """            test_input_edges(out,record)
            test_pause_edges(out,record)
            test_audio_edges(out,record)
            test_track_edges(out,record)
            test_save_edges(out,record)
            test_guide_edges(out,record)
            test_reset_edges(out,record)
            test_resource_storm(out,record)
"""
anchor = "    except Exception as e:record(a.case or 'HARNESS',False,'QEMU test workflow completes',str(e))"
assert anchor in src
src = src.replace(anchor, calls + anchor, 1)
p.write_text(src, encoding="utf-8")

src = p.read_text(encoding="utf-8")
hw = re.search(r"HARDWARE=\[(.*?)\]", src, re.S).group(1)
ids = [x.strip().strip("'") for x in hw.replace("\n", "").split(",")]
print("hardware", len(ids))
print([i for i in ids if i in ("INPUT-03", "INPUT-04", "PAUSE-01", "AUDIO-05", "TRACK-02", "SAVE-03", "GUIDE-02", "RESET-01", "RES-01")])
core = re.search(r"CORE=\[(.*?)\]", src, re.S).group(1)
cids = [x.strip().strip("'") for x in core.replace("\n", "").split(",")]
print("core", len(cids), "total", len(cids) + len(ids))
