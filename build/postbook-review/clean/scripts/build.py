#!/usr/bin/env python3
"""Linux build; no downloaded libraries, BIOS or ROMs required."""
import subprocess,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def run(*args): subprocess.run(args,cwd=ROOT,check=True)
def main():
    (ROOT/'build').mkdir(exist_ok=True)
    run(sys.executable,'scripts/check_species.py')
    run(sys.executable,'scripts/build_game.py')
    run(sys.executable,'scripts/generate_resources.py')
    for name,filename in [('rom','feather.gba'),('music','music.pcm'),('effects','effects.pcm')]:
        run('arm-none-eabi-objcopy','-I','binary','-O','elf32-littlearm','-B','arm',f'build/{filename}',f'build/{name}.o')
    src=['src/kernel/start.S','src/kernel/main.c','src/kernel/drivers.c','src/kernel/runtime.c',
         'src/kernel/services.c','src/gba/bus.c','src/gba/cpu.c','tests/core_test.c',
         'src/game/rules.c','tests/game_rules_test.c','tests/game_extensions_test.c','tests/state_edges.c','build/rom.o','build/music.o','build/effects.o']
    run('arm-none-eabi-gcc','-mcpu=arm926ej-s','-marm','-O2','-std=c99','-ffreestanding','-fno-builtin',
        '-Wall','-Wextra','-Werror','-DGAME_RULES_KERNEL','-Isrc/gba','-Isrc/kernel','-Ibuild','-nostdlib',
        '-Wl,-z,noexecstack','-Wl,-T,src/kernel/link.ld','-Wl,-Map,build/kernel.map',*src,'-lgcc','-o','build/kernel.elf')
    run('arm-none-eabi-objcopy','-O','binary','build/kernel.elf','build/kernel.bin')
    run('arm-none-eabi-size','build/kernel.elf')
    print('Built build/kernel.elf and build/feather.gba')
if __name__=='__main__':main()
