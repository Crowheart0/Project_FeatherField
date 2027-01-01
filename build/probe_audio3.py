import sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
from qemu_session import Session

out = ROOT / 'tests' / 'single' / 'AUDIO-03'
out.mkdir(parents=True, exist_ok=True)
s = Session(out)
try:
    s.until(lambda: "SELFTEST failures=" in s.log())
    s.until(lambda: s.stats().get('phase') == 0 and s.stats().get('ins', 0) > 100000)
    s.tap_to_phase('ret', 7)
    s.tap_to_phase('z', 8)
    s.tap_to_phase('ret', 1)
    s.press('esc')
    s.until(lambda: s.state()['phase'] == 13)
    cur = s.state()['menu_row']
    for _ in range((5 - cur) % 8):
        s.press('down')
    s.until(lambda: s.state()['menu_row'] == 5)
    seq = []
    for i in range(3):
        s.press('z'); time.sleep(.8)
        st = s.stats()
        seq.append((st.get('playing'), st.get('fault'), s.state()['audio_off']))
        print(f'toggle{i+1}: playing={st.get("playing")} audio_off={s.state()["audio_off"]} '
              f'fault={st.get("fault")}', flush=True)
    s.press('z'); time.sleep(.6)                    # back to music on
    print('restored audio_off', s.state()['audio_off'], 'fault', s.stats()['fault'])
    print('AUDIO-03 probe result:', 'PASS' if s.stats()['fault'] == 0 else 'FAIL')
finally:
    try:
        s.close()
    except Exception as exc:
        print('close', exc)
