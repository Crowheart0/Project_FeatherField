"""Render the wharf screen for both waters from the host previewer."""
import subprocess
from pathlib import Path

base = Path("src/game/preview.c")
src = base.read_text(encoding="utf-8").replace(
    "if(game_state.phase!=FRAMING) exit(1);", "if(0) exit(1);")

anchor = 'game_state.phase=SEA_PORT;redraw();save(dir,"sea-port");'
assert anchor in src, "wharf frame anchor missing"
open_src = src.replace(anchor, 'game_state.sea_route=1;' + anchor, 1)

Path("build").mkdir(exist_ok=True)
Path("build/preview_inner.c").write_text(src, encoding="utf-8")
Path("build/preview_open.c").write_text(open_src, encoding="utf-8")

gcc = r"C:\MinGW\bin\gcc.exe"
for name, out in (("preview_inner", "build/prevshots"), ("preview_open", "build/prevopen")):
    r = subprocess.run([gcc, "-std=c99", "-O2", "-funsigned-char", "-Isrc/game",
                        "-Ibuild/game_assets", f"build/{name}.c", "src/game/rules.c",
                        "-o", f"build/{name}.exe"], capture_output=True, text=True)
    print(name, "compile rc", r.returncode, r.stderr[-300:] if r.returncode else "")
    if r.returncode == 0:
        Path(out).mkdir(parents=True, exist_ok=True)
        rr = subprocess.run([f"build/{name}.exe", out], capture_output=True, text=True)
        print(name, "run rc", rr.returncode, rr.stderr[-200:] if rr.returncode else "")
print("done")
