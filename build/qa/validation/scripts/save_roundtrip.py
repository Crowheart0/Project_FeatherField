#!/usr/bin/env python3
"""G14: multi-save persistence. Play in one QEMU session, save a slot, quit;
boot a second session over the same RAM file and load the slot back."""
import hashlib
import json
import shutil
import tempfile
import time
from pathlib import Path
from PIL import Image
from qemu_session import ROOT, Session


def capture(s, out, name):
    Image.open(s.screenshot(name+'.ppm')).save(out/(name+'.png'))


def main():
    out = ROOT/'tests/save-roundtrip'
    out.mkdir(exist_ok=True)
    keeper = tempfile.TemporaryDirectory(prefix='feather-persist-')
    shared = Path(keeper.name)/'shared.bin'
    first = ROOT/'build/save-session-a'
    second = ROOT/'build/save-session-b'
    with Session(first, ram_path=shared) as a:
        a.until(lambda: a.stats().get('phase') == 0)
        a.tap_to_phase('ret', 7)
        a.tap_to_phase('z', 8)
        a.tap_to_phase('ret', 1)
        a.observe()  # photograph the robin: score 6, seen 1
        state = a.state()
        assert state['score'] == 6 and state['seen'] == 1, state
        a.press('esc')
        a.until(lambda: a.state()['phase'] == 13 and a.state()['menu_screen'] == 0)
        a.press('down')
        a.until(lambda: a.state()['menu_row'] == 1)
        a.press('z')
        a.until(lambda: a.state()['menu_screen'] == 1)
        capture(a, out, 'save-menu')
        a.press('z')  # slot 1
        a.until(lambda: a.state()['menu_screen'] == 0)
        assert a.state()['save_slots_0'] >> 31, a.state()
        a.press('esc')  # back to the field
        a.until(lambda: a.state()['phase'] == 1)
        time.sleep(.2)
        capture(a, out, 'before-reboot')
    with Session(second, ram_path=shared) as b:
        b.until(lambda: b.stats().get('phase') == 0)
        b.press('esc')  # pause from the title
        b.until(lambda: b.state()['phase'] == 13 and b.state()['menu_screen'] == 0)
        assert b.state()['save_slots_0'] >> 31, b.state()
        b.press('down'); b.press('down')
        b.until(lambda: b.state()['menu_row'] == 2)
        b.press('z')
        b.until(lambda: b.state()['menu_screen'] == 2)
        capture(b, out, 'load-menu')
        b.press('z')  # load slot 1
        b.until(lambda: b.state()['menu_screen'] == 0)
        b.press('z')  # resume
        b.until(lambda: b.state()['phase'] == 1)
        restored = b.state()
        assert restored['score'] == 6 and restored['seen'] == 1, restored
        time.sleep(.2)
        capture(b, out, 'after-reboot')
    shutil.copyfile(first/'events.json', out/'events-a.json')
    shutil.copyfile(second/'events.json', out/'events-b.json')
    (out/'summary.json').write_text(json.dumps({'id': 'G14', 'status': 'PASS',
        'method': 'two QEMU sessions over one shared memory-backend RAM file',
        'sha256_rom': hashlib.sha256((ROOT/'build/feather.gba').read_bytes()).hexdigest()}, indent=2)+'\n')
    print('PASS G14: a menu save survives a full QEMU reboot and loads in a second session.')


if __name__ == '__main__':
    main()
