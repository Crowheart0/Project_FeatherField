import sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
from qemu_session import Session

out = ROOT / 'tests' / 'single' / 'SAVE-04'
s = Session(out)


def mark(label, extra=''):
    st = s.state()
    print(f'{label}: phase={st["phase"]} screen={st["menu_screen"]} row={st["menu_row"]} '
          f'req={st["save_request"]} slot2={hex(st["save_slots_2"])} {extra}', flush=True)


try:
    s.until(lambda: "SELFTEST failures=" in s.log())
    s.until(lambda: s.stats().get('phase') == 0 and s.stats().get('ins', 0) > 100000)
    s.tap_to_phase('ret', 7); s.tap_to_phase('z', 8); s.tap_to_phase('ret', 1)
    mark('field')
    s.press('esc'); s.until(lambda: s.state()['phase'] == 13); mark('pause')
    s.press('down'); s.until(lambda: s.state()['menu_row'] == 1); mark('row1')
    s.press('z'); s.until(lambda: s.state()['menu_screen'] == 1); mark('save page')
    s.press('down'); s.press('down'); s.until(lambda: s.state()['menu_row'] == 2); mark('slot2')
    s.press('z'); time.sleep(1.0); mark('after save')
    s.until(lambda: s.state()['menu_screen'] == 0 and s.state()['save_request'] == 0); mark('save settled')
    for i in range(2):
        if s.state()['phase'] != 13:
            s.press('esc'); s.until(lambda: s.state()['phase'] == 13)
        for _ in range(3):
            s.press('up')
        s.until(lambda: s.state()['menu_row'] == 0)
        mark(f'load{i} row0')
        s.press('down'); s.press('down'); s.until(lambda: s.state()['menu_row'] == 2)
        mark(f'load{i} row2')
        s.press('z'); s.until(lambda: s.state()['menu_screen'] == 2)
        mark(f'load{i} page')
        s.press('down'); s.press('down'); s.until(lambda: s.state()['menu_row'] == 2)
        s.press('z'); s.until(lambda: s.state()['menu_screen'] == 0)
        mark(f'load{i} done')
        s.press('z'); s.until(lambda: s.state()['phase'] == 1)
        mark(f'load{i} resumed')
finally:
    try:
        s.close()
    except Exception as exc:
        print('close', exc)
