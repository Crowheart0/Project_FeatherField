#!/usr/bin/env python3
"""After build.py run python3 -B scripts/qa/world_matrix.py [T67].

T67 runs the real sea_pick function in a private ARM kernel in QEMU.
Other cases are native C fixtures, not evidence of device or disk behavior.
T81 uses distinct deterministic starting states, not independent save disks.
"""
import argparse
import ast
from pathlib import Path
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parents[2]
SOURCE = 'scripts/qa/world_matrix.c'
CASES = 'T61 T65 T67 T68 T71 T78 T79 T81 T82 T83'.split()
sys.path.insert(0, str(ROOT/'scripts'))
from run import command


def water(folder):
    # Link a diagnostic entry point in temporary files. Neither the normal
    # kernel nor the cartridge's ROM and persistent disk are output targets.
    tree = ast.parse((ROOT/'scripts/build.py').read_text())
    src = next(ast.literal_eval(n.value) for n in ast.walk(tree)
               if isinstance(n,ast.Assign) and getattr(n.targets[0],'id','')=='src')
    main = (ROOT/'src/kernel/main.c').read_text()
    mark = 'game_state_view=(uint32_t)game.ewram;'
    if main.count(mark)!=1:
        raise RuntimeError('Kernel entry changed. Review the water probe.')
    (folder/'main.c').write_text(main.replace(mark,mark+' extern void world_probe(void);world_probe();'))
    src[src.index('src/kernel/main.c')] = folder/'main.c'
    src[src.index('src/game/rules.c')] = SOURCE
    elf = folder/'water.elf'
    subprocess.run(['arm-none-eabi-gcc','-mcpu=arm926ej-s','-marm','-O2','-std=c99',
                    '-ffreestanding','-fno-builtin','-Wall','-Wextra','-Werror','-DGAME_RULES_KERNEL',
                    '-DWORLD_ARM','-Isrc/gba','-Isrc/kernel','-Ibuild','-Isrc/game','-nostdlib',
                    '-Wl,-z,noexecstack','-Wl,-T,src/kernel/link.ld',*src,'-lgcc','-o',elf],
                   cwd=ROOT,check=True)
    args = command(display='none',audio='none',mem_path=folder/'fresh.ram')
    args[args.index('-kernel')+1] = str(elf)
    serial = folder/'uart.log'
    with subprocess.Popen(args+['-serial','file:'+str(serial)],cwd=ROOT) as proc:
        try:
            deadline = time.monotonic()+75
            while time.monotonic()<deadline:
                if proc.poll() is not None:
                    raise RuntimeError('Water probe exited')
                log = serial.read_text(errors='replace') if serial.exists() else ''
                if 'READY ROM=' in log:
                    break
                time.sleep(.04)
            else:
                raise TimeoutError('Water probe did not boot')
        finally:
            proc.terminate()
            proc.wait(timeout=10)
    print('\n'.join(s for s in log.splitlines() if s.startswith(('WATER ','T67 ','SELFTEST ','READY ROM='))))
    if 'SELFTEST failures=0\n' not in log or 'T67 ARM cases=1536 errors=0\n' not in log:
        raise RuntimeError('ARM route table or boot self-test failed')
    print('T67 PASS ARM cases=1536')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('case',nargs='?',choices=CASES)
    selected = parser.parse_args().case
    with tempfile.TemporaryDirectory(prefix='world-matrix-') as d:
        folder = Path(d)
        failed = []
        if selected!='T67':
            args = ['gcc','-O2','-std=c99','-Isrc/game','-Ibuild/game_assets',SOURCE]
            obj,exe = folder/'render.o', folder/'matrix'
            subprocess.run([*args,'-DWORLD_VIEW','-c','-o',obj],cwd=ROOT,check=True)
            subprocess.run([*args,'-Wall','-Wextra','-Werror',obj,'-lm','-o',exe],cwd=ROOT,check=True)
            for case in ([selected] if selected else CASES):
                if case!='T67' and subprocess.run([exe,case],cwd=ROOT).returncode:
                    failed.append(case)
        if selected is None or selected=='T67':
            water(folder)
        if failed:
            raise SystemExit('Host checks failed: '+', '.join(failed))
        print('Only T67 runs in the diagnostic kernel. All other groups are native C fixtures.')


if __name__=='__main__':
    main()
