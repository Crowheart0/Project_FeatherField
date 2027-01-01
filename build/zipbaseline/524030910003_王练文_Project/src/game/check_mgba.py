#!/usr/bin/env python3
"""Verify actual GBA ROM boot and Mode 3 VRAM using mGBA's CLI debugger.

Run after build_game.py. Builds its native reference and saves the mGBA framebuffer.
This independent emulator check supplements, and does not replace, QEMU tests.
"""
from pathlib import Path
import os
import re
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[2]


def main():
    mgba = shutil.which("mgba") or "/usr/games/mgba"
    out = ROOT / "build/game_assets"
    preview=ROOT/'build/game_preview'
    subprocess.run(['gcc','-std=c99','-O2','-I'+str(out),str(ROOT/'src/game/preview.c'),
                    str(ROOT/'src/game/rules.c'),'-o',str(preview)],check=True)
    subprocess.run([str(preview),str(out)],check=True)
    env = dict(os.environ, SDL_VIDEODRIVER="dummy", SDL_AUDIODRIVER="dummy")
    commands = "frame\n" * 40 + "x/4 0x02000000 66\nx/2 0x06000000 38400\nquit\n"
    run = subprocess.run([mgba, "-d", "-C", "audioSync=0", "-C", "videoSync=0",
                          str(ROOT / "build/feather.gba")], input=commands,
                         text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                         env=env, timeout=30, check=True)
    (out / "mgba-debugger.log").write_text(run.stdout)
    assert re.search(r"^080[0-9A-Fa-f]{5}:", run.stdout, re.M), "ROM misdetected as multiboot: expected cartridge PC region 0x08000000"
    state = re.search(r"0x02000000: ([0-9A-Fa-f ]+)", run.stdout)
    assert state and state[1].split() == ["46454154", "00000000", "00000000", "00000000"], "invalid boot state"
    state_words=[]
    for address,row in re.findall(r"^0x([0-9A-Fa-f]{8}): ([0-9A-Fa-f ]+)$",run.stdout,re.M):
        if 0x02000000<=int(address,16)<0x02000108:
            state_words.extend(int(v,16) for v in row.split())
    assert len(state_words)==66 and state_words[4]==9 and state_words[13:31]==[0]*18 and state_words[36]==0, "invalid strategy/focus/assignment initial state"
    assert b'12 MAPS / 4 REGIONS / 30 BIRDS' in (ROOT/'build/feather.gba').read_bytes(), 'old title screen in cartridge'
    words = []
    for address, row in re.findall(r"^0x([0-9A-Fa-f]{8}): ([0-9A-Fa-f ]+)$", run.stdout, re.M):
        if 0x06000000 <= int(address, 16) < 0x06012C00:
            words.extend(int(v, 16) for v in row.split())
    assert len(words) == 38400, f"expected full VRAM framebuffer, got {len(words)} pixels"
    pixels = bytearray()
    for value in words:
        pixels.extend([(value & 31) * 255 // 31, ((value >> 5) & 31) * 255 // 31,
                       ((value >> 10) & 31) * 255 // 31])
    screenshot = b"P6\n240 160\n255\n" + pixels
    (out / "mgba-title.ppm").write_bytes(screenshot)
    assert screenshot == (out / "title.ppm").read_bytes(), "mGBA VRAM differs from original renderer"
    evidence=ROOT/'tests/mgba';evidence.mkdir(parents=True,exist_ok=True)
    shutil.copy2(out/'mgba-debugger.log',evidence/'mgba-debugger.log')
    from PIL import Image
    Image.open(out/'mgba-title.ppm').save(evidence/'mgba-title.png')
    print("PASS G09 mGBA cartridge entry, ABI state, DMA3 and all 38400 Mode 3 pixels")


if __name__ == "__main__":
    main()
