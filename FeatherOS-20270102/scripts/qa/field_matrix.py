#!/usr/bin/env python3
"""Host-only supplement. Run after build.py: python3 -B scripts/qa/field_matrix.py [T13].

Uses native C copies of the cartridge rules and renderer. Coordinates, RNG,
focus positions, times and map entry are constructed where required. Two
in-memory histories and menu acknowledgements are not persistent save slots.
This does not check PL050, PL110, F5/F9, saving, cold starts or human timing.
"""
import argparse
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[2]
CASES = 'T08 T09 T10 T12 T13 T28 T29 T58 T59 T65 T71 T100'.split()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('case', nargs='?', choices=CASES)
    selection = parser.parse_args().case
    with tempfile.TemporaryDirectory(prefix='field-matrix-') as folder:
        obj = Path(folder)/'render.o'
        exe = Path(folder)/'matrix'
        compile_args = ['gcc', '-O2', '-std=c99', '-Wall', '-Wextra', '-Isrc/game',
                        '-Ibuild/game_assets', 'scripts/qa/field_matrix.c']
        subprocess.run([*compile_args, '-DMATRIX_VIEW', '-c', '-o', obj], cwd=ROOT, check=True)
        subprocess.run([*compile_args, obj, '-o', exe], cwd=ROOT, check=True)
        failed = []
        for case in ([selection] if selection else CASES):
            if subprocess.run([exe,case], cwd=ROOT).returncode:
                failed.append(case)
        if failed:
            raise SystemExit('Failed host checks: '+', '.join(failed))
        print('Host only: constructed inputs. Storage, live controls and display require separate QEMU tests.')


if __name__=='__main__':
    main()
