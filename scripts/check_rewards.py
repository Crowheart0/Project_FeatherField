#!/usr/bin/env python3
"""G12: clear the first map, receive JIU's parting gift, and see it in the
outfitter - all through player-accessible controls in real QEMU."""
import hashlib
import json
import shutil
import time
from PIL import Image
from qemu_session import ROOT, Session


def capture(s, out, name):
    Image.open(s.screenshot(name+'.ppm')).save(out/(name+'.png'))


def choose(s, slot):
    for field, key, target in [('habitat', 'right', slot//3), ('selection', 'down', slot % 3)]:
        for _ in range(6):
            if s.state()[field] == target:
                break
            s.key(key, 120)
            time.sleep(.27)
        else:
            raise RuntimeError(('Cannot select', slot, field, s.state()))


def main(out=None):
    out = out or ROOT/'tests/rewards'
    out.mkdir(parents=True,exist_ok=True)
    raw = out/'device'
    with Session(raw) as s:
        s.until(lambda: s.stats().get('phase') == 0)
        s.tap_to_phase('ret', 7)
        capture(s, out, 'map-before')
        # A visible collection entry exists even before the first gift.
        s.tap_to_phase('esc',13)
        for _ in range(4): s.press('down')
        s.tap_to_phase('a',19)
        capture(s,out,'case-empty')
        assert s.state()['reward_flags']==0
        s.tap_to_phase('b',13)
        s.tap_to_phase('esc',7)
        # First survey: three species clear the Nanhui map.
        s.tap_to_phase('z', 8)
        s.tap_to_phase('ret', 1)
        for slot in [0, 4, 8]:
            choose(s, slot)
            s.observe()
        state = s.state()
        assert state['cleared_mask'] & 1, state
        s.tap_to_phase('shift_r', 3)
        s.tap_to_phase('x', 7)
        # The parting talk replaces the briefing after the clear.
        s.tap_to_phase('z', 8)
        assert s.state()['guide_step'] == 0
        capture(s, out, 'reward-talk')
        for _ in range(6):
            s.press('z')
        s.until(lambda: s.state()['guide_step'] == 6)
        s.press('z')
        s.until(lambda: s.state()['guide_step'] == 7)
        time.sleep(.3)
        capture(s, out, 'reward-gift')
        s.press('z')
        s.until(lambda: s.state()['phase'] == 18)  # the keepsake flies to the centre
        s.until(lambda:s.state()['focus_ticks']==0)
        assert s.state()['phase']==18 and s.state()['reward_flags']==1
        s.press('a')
        s.until(lambda: s.state()['phase'] == 7)
        rewarded = s.state()
        assert rewarded['reward_flags'] & 1 and rewarded['pin'] == 1, rewarded
        # No movement input is needed to redraw the whole map.
        time.sleep(.65)
        capture(s,out,'map-after-reward')
        before=Image.open(out/'map-before.png').crop((20,86,620,320))
        after=Image.open(out/'map-after-reward.png').crop((20,86,620,320))
        matched=sum(a==b for a,b in zip(before.getdata(),after.getdata()))
        assert matched/(before.width*before.height)>.70, 'Map was not restored automatically'
        s.tap_to_phase('esc',13)
        for _ in range(4): s.press('down')
        time.sleep(.2)
        capture(s,out,'pause-keepsakes')
        s.tap_to_phase('a',19)
        assert s.state()['menu_row']==0 and s.state()['reward_flags']&1
        time.sleep(.25)
        capture(s,out,'case-tide-pin')
        s.press('right')
        assert s.state()['phase']==19 and s.state()['menu_row']==0
        s.tap_to_phase('esc',13)
        assert s.state()['menu_row']==4 and s.state()['pause_return']==7
        s.tap_to_phase('b',7)
        s.tap_to_phase('tab',3)
        s.tap_to_phase('ret',19)
        assert s.state()['reward_flags']&1
        s.tap_to_phase('b',3)
        s.tap_to_phase('b',7)
        # The outfitter grows a PIN row; the keepsake shows and cycles.
        s.tap_to_phase('x', 10)
        s.tap_to_phase('tab', 11)
        for _ in range(5):
            s.press('down')
        s.until(lambda: s.state()['wardrobe_row'] == 5)
        time.sleep(.3)
        capture(s, out, 'wardrobe-pin')
        assert s.state()['pin'] == 1
        s.press('right')
        s.until(lambda: s.state()['pin'] == 0)
        s.press('right')
        s.until(lambda: s.state()['pin'] == 1)
        assert not s.state()['filter'] and not s.state()['bonus_track']
    shutil.copyfile(raw/'events.json', out/'events.json')
    (out/'summary.json').write_text(json.dumps({'id': 'G12', 'status': 'PASS',
        'method': 'QEMU keyboard input and read-only guest state',
        'sha256_rom': hashlib.sha256((ROOT/'build/feather.gba').read_bytes()).hexdigest()}, indent=2)+'\n')
    print('PASS G12: JIU\'s parting talk grants the tide pin; the outfitter grows a PIN row and empty and collected cases open from pause and atlas; reward returns to a fully drawn map without movement.')
    return dict(flags=rewarded['reward_flags'],pin=rewarded['pin'],restored_pixels=round(matched/(before.width*before.height),3))


if __name__ == '__main__':
    main()
