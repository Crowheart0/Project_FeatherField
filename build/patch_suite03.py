from pathlib import Path

p = Path("scripts/test.py")
src = p.read_text(encoding="utf-8")
bad = """            test_input_edges(out,record)
            test_pause_edges(out,record)
            test_audio_edges(out,record)
            test_track_edges(out,record)
            test_save_edges(out,record)
            test_guide_edges(out,record)
            test_reset_edges(out,record)
            test_resource_storm(out,record)
"""
good = "".join("        " + line.strip() + "\n" for line in bad.strip().splitlines())
if bad in src:
    src = src.replace(bad, good, 1)
    p.write_text(src, encoding="utf-8")
    print("indented to try-body level")
else:
    print("pattern not found")
