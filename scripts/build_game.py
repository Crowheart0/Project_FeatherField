#!/usr/bin/env python3
"""Build the original ARM-only GBA ROM from any working directory."""
from pathlib import Path
import argparse
import importlib.util
import os
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / "build")
    args = parser.parse_args()
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    prefix = os.environ.get("CROSS_COMPILE", "arm-none-eabi-")
    cc, objcopy = prefix + "gcc", prefix + "objcopy"
    if not shutil.which(cc):
        raise SystemExit("Install gcc-arm-none-eabi and binutils-arm-none-eabi, then run with Python 3 on Linux.")
    spec = importlib.util.spec_from_file_location("landscapes", ROOT / "resources/game/make_backgrounds.py")
    landscapes = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(landscapes)
    assets = out / "game_assets"
    landscapes.generate(assets)
    source = ROOT / "src/game"
    elf, rom = out / "game.elf", out / "feather.gba"
    subprocess.run([cc, "-mcpu=arm7tdmi", "-marm", "-O2", "-std=c99", "-Wall", "-Wextra",
                    "-ffreestanding", "-fno-builtin", "-fno-common", "-fno-unwind-tables",
                    "-fno-asynchronous-unwind-tables", "-nostdlib", "-I", str(assets),
                    "-T", str(source / "link.ld"), "-Wl,--build-id=none", "-Wl,-z,noexecstack",
                    "-Wl,-Map=" + str(out / "game.map"),
                    str(source / "start.S"), str(source / "game.c"), str(source / "rules.c"),
                    "-o", str(elf)], check=True)
    subprocess.run([objcopy, "-O", "binary", str(elf), str(rom)], check=True)
    data = bytearray(rom.read_bytes())
    data[0xBD] = (-sum(data[0xA0:0xBD]) - 0x19) & 0xFF
    # A cartridge larger than EWRAM cannot be mistaken for a multiboot image.
    # mGBA 0.10.5 GBAIsMB otherwise classifies our small BIOS-free startup as MB.
    padded_size = 512 * 1024
    while padded_size < len(data):
        padded_size *= 2
    data.extend(b"\xff" * (padded_size - len(data)))
    rom.write_bytes(data)
    print(f"Built {rom} ({len(data)} bytes); ARM-only, BIOS-free, original assets")


if __name__ == "__main__":
    main()
