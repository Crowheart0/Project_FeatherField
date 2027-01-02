#!/usr/bin/env python3
"""Linux build; no downloaded libraries, BIOS or ROMs required."""
import subprocess,sys,json
from build_stamp import inputs,artifacts
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def run(*args): subprocess.run(args,cwd=ROOT,check=True)
def photo_layout():
    """Bind the import destination to this build, never to an old ROM's BSS layout."""
    import os
    nm=os.environ.get('CROSS_COMPILE','arm-none-eabi-')+'nm'
    symbols={}
    for line in subprocess.check_output([nm,'-S','build/game.elf'],cwd=ROOT,text=True).splitlines():
        parts=line.split()
        if len(parts)==4 and parts[3] in ('game_state','sea_prints'):
            if parts[3] in symbols: raise SystemExit('Duplicate album symbol')
            symbols[parts[3]]=(int(parts[0],16)-0x02000000,int(parts[1],16))
    pos,n=symbols.get('sea_prints',(0,0))
    if symbols.get('game_state')!=(0,3584) or n!=12*48*48*2 or pos<3584 or pos+n>0x40000:
        raise SystemExit('Album layout changed. Review the journal reader before building.')
    (ROOT/'build/photo_layout.h').write_text(f'#define PHOTO_DEST_OFFSET 0x{pos:x}u\n',encoding='ascii')
    print(f'Album layout: state=3584, sea_prints=0x{pos:x}+{n} bytes',flush=True)

def main():
    (ROOT/'build').mkdir(exist_ok=True)
    before=inputs(ROOT)
    run(sys.executable,'scripts/check_species.py')
    run(sys.executable,'scripts/build_game.py')
    photo_layout()
    run(sys.executable,'scripts/generate_resources.py')
    for name,filename in [('rom','feather.gba'),('music','music.pcm'),('effects','effects.pcm')]:
        run('arm-none-eabi-objcopy','-I','binary','-O','elf32-littlearm','-B','arm',f'build/{filename}',f'build/{name}.o')
    src=['src/kernel/start.S','src/kernel/main.c','src/kernel/drivers.c','src/kernel/runtime.c',
         'src/kernel/services.c','src/gba/bus.c','src/gba/cpu.c','tests/core_test.c',
         'src/game/rules.c','tests/game_rules_test.c','tests/game_extensions_test.c','tests/state_edges.c','tests/journey_test.c','build/rom.o','build/music.o','build/effects.o']
    run('arm-none-eabi-gcc','-mcpu=arm926ej-s','-marm','-O2','-std=c99','-ffreestanding','-fno-builtin',
        '-Wall','-Wextra','-Werror','-DGAME_RULES_KERNEL','-Isrc/gba','-Isrc/kernel','-Ibuild','-nostdlib',
        '-Wl,-z,noexecstack','-Wl,-T,src/kernel/link.ld','-Wl,-Map,build/kernel.map',*src,'-lgcc','-o','build/kernel.elf')
    run('arm-none-eabi-objcopy','-O','binary','build/kernel.elf','build/kernel.bin')
    run('arm-none-eabi-size','build/kernel.elf')
    if inputs(ROOT)!=before:
        raise SystemExit('Source files changed during build. Rebuild before testing.')
    stamp=dict(sources=before,sha256=artifacts(ROOT))
    (ROOT/'build/inputs.json').write_text(json.dumps(stamp,indent=2)+'\n')
    print('Built build/kernel.elf and build/feather.gba')
if __name__=='__main__':main()
