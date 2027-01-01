"""Render the two crossing events with the host previewer."""
import subprocess
from pathlib import Path

base = Path("src/game/preview.c")
src = base.read_text(encoding="utf-8").replace(
    "if(game_state.phase!=FRAMING) exit(1);", "if(0) exit(1);")

anchor = "    game_state.phase=SEAWATCH;game_state.sea_day=1;game_state.sea_clock=120;"
assert anchor in src
variants = {"dinghy": 3, "dolphins": 4}

Path("build").mkdir(exist_ok=True)
gcc = r"C:\MinGW\bin\gcc.exe"
for name, ev in variants.items():
    injected = (anchor + "\n    game_state.sea_event=%du;"
                "game_state.sea_event_clock=game_state.sea_clock+240u;" % ev)
    text = src.replace(anchor, injected, 1)
    srcfile = Path(f"build/preview_{name}.c")
    srcfile.write_text(text, encoding="utf-8")
    exe = f"build/preview_{name}.exe"
    r = subprocess.run([gcc, "-std=c99", "-O2", "-funsigned-char", "-Isrc/game",
                        "-Ibuild/game_assets", str(srcfile), "src/game/rules.c",
                        "-o", exe], capture_output=True, text=True)
    print(name, "compile rc", r.returncode, r.stderr[-300:] if r.returncode else "")
    if r.returncode == 0:
        out = f"build/evshots-{name}"
        Path(out).mkdir(parents=True, exist_ok=True)
        rr = subprocess.run([exe, out], capture_output=True, text=True)
        print(name, "run rc", rr.returncode, rr.stderr[-200:] if rr.returncode else "")
print("done")
