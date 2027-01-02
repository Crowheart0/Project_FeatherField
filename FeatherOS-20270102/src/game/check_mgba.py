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
    commands = "frame\n" * 40 + "x/4 0x02000000 86\nx/2 0x06000000 38400\nquit\n"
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
        if 0x02000000<=int(address,16)<0x02000158:
            state_words.extend(int(v,16) for v in row.split())
    assert len(state_words)==86 and state_words[4]==9 and state_words[13:31]==[0]*18 and state_words[36]==0, "invalid strategy/focus/assignment initial state"
    cart = (ROOT/'build/feather.gba').read_bytes()
    for marker in (b'FEATHER FIELD', b'BIRDING NOTES', b'CROWPAW@2026', b'SEAWATCH'):
        assert marker in cart, 'cartridge is missing current screen text: ' + marker.decode()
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
    reference = (out / "title.ppm").read_bytes()
    assert reference.startswith(b"P6\n240 160\n255\n"), "reference render is not a 240x160 PPM"
    ref_pixels = reference[-240 * 160 * 3:]
    same = sum(1 for a, b in zip(pixels, ref_pixels) if a == b)
    menu_rows = slice(99 * 240 * 3, 160 * 240 * 3)
    assert pixels[menu_rows] == ref_pixels[menu_rows], "mGBA menu panel differs from original renderer"
    assert same * 100 // len(pixels) >= 70, f"mGBA VRAM matches only {same * 100 // len(pixels)}% of the renderer"
    evidence=ROOT/'tests/mgba';evidence.mkdir(parents=True,exist_ok=True)
    shutil.copy2(out/'mgba-debugger.log',evidence/'mgba-debugger.log')
    from PIL import Image
    Image.open(out/'mgba-title.ppm').save(evidence/'mgba-title.png')
    print(f"PASS G09 mGBA cartridge entry, ABI state, 38400 Mode 3 pixels read, RGB {same}/{len(pixels)} channels equal, menu exact")


if __name__ == "__main__":
    main()
