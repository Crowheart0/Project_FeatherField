import sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
from qemu_session import Session

out = ROOT / 'tests' / 'single' / 'AUDIO-03'
s = Session(out)


def snap(tag):
    st, g = s.stats(), s.state()
    print(f'{tag}: phase={g["phase"]} row={g["menu_row"]} audio_off={g["audio_off"]} '
          f'playing={st.get("playing")} fault={st.get("fault")}', flush=True)


try:
    s.until(lambda: "SELFTEST failures=" in s.log())
    s.until(lambda: s.stats().get('phase') == 0 and s.stats().get('ins', 0) > 100000)
    s.tap_to_phase('ret', 7); s.tap_to_phase('z', 8); s.tap_to_phase('ret', 1)
    for i in range(3):
        if s.state()['phase'] != 13:
            s.press('esc'); s.until(lambda: s.state()['phase'] == 13)
        cur = s.state()['menu_row']
        for _ in range((5 - cur) % 8):
            s.press('down')
        s.until(lambda: s.state()['menu_row'] == 5)
        snap(f'before{i+1}')
        s.press('z'); time.sleep(.9)
        snap(f'after{i+1}')
finally:
    try:
        s.close()
    except Exception as exc:
        print('close', exc)
