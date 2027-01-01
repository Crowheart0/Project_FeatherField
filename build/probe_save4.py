import sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
from qemu_session import Session

out = ROOT / 'tests' / 'single' / 'SAVE-04'
out.mkdir(parents=True, exist_ok=True)
s = Session(out)
try:
    s.until(lambda: "SELFTEST failures=" in s.log())
    s.until(lambda: s.stats().get('phase') == 0 and s.stats().get('ins', 0) > 100000)
    s.tap_to_phase('ret', 7); print('map', s.state()['phase'])
    s.tap_to_phase('z', 8); print('guide', s.state()['phase'])
    s.tap_to_phase('ret', 1); print('field', s.state()['phase'])
    s.press('esc'); print('pause', s.state()['phase'], s.state()['menu_row'])
    s.press('down'); print('row', s.state()['menu_row'])
    s.press('z'); print('screen', s.state()['menu_screen'], 'row', s.state()['menu_row'])
    s.press('down'); print('row2', s.state()['menu_row'])
    s.press('down'); print('row3', s.state()['menu_row'])
    s.press('z'); time.sleep(1.2)
    st = s.state()
    print('saved', st['menu_screen'], hex(st['save_slots_2']), 'req', st['save_request'], 'res', st['save_result'])
finally:
    try:
        s.close()
    except Exception as exc:
        print('close', exc)
