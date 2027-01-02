#!/usr/bin/env python3
"""G15: ordinary keyboard burst choice, real photo and familiar local revisit."""
import hashlib,json,time
from PIL import Image
from qemu_session import ROOT,Session
from check_rewards import choose,capture

def signed(v): return v-2**32 if v>=2**31 else v
def main():
    out=ROOT/'tests/field-update';out.mkdir(exist_ok=True)
    with Session(ROOT/'build/field-update-session') as s:
        s.start_field()
        s.until(lambda:not s.state()['flock_ticks'])
        choose(s,4)
        energy=s.state()['energy']
        s.tap_to_phase('a',16)
        s.center_bird()
        time.sleep(.2)
        capture(s,out,'find-burst')
        before=s.state()
        anchor=(120+signed(before['bird_x'])-signed(before['camera_x']),
                56+signed(before['bird_y'])-signed(before['camera_y']))
        s.press('ret')
        s.until(lambda:s.state()['phase'] in (4,6))
        state=s.state()
        assert state['focus_stage']==2 and state['observations']==0,state
        if state['phase']==6:
            s.frame_bird()
        else:
            assert anchor==(120+signed(state['bird_x'])-signed(state['camera_x']),
                            56+signed(state['bird_y'])-signed(state['camera_y'])),state
        capture(s,out,'burst-focus')
        s.lock_focus()
        s.until(lambda:s.state()['phase'] in (1,5))
        done=s.state()
        assert done['observations']==1 and done['region_seen_0']&16,done
        assert done['energy']==energy-4,done # wetland travel + base 2 + burst 1
        s.until(lambda:s.state()['phase']==1)
        s.press('ret') # new local survey, permanent provincial record remains
        s.until(lambda:s.state()['phase']==1 and s.state()['observations']==0)
        s.until(lambda:not s.state()['flock_ticks'])
        choose(s,4)
        s.tap_to_phase('a',16)
        familiar=s.state()
        dx=signed(familiar['bird_x'])-signed(familiar['camera_x'])
        dy=signed(familiar['bird_y'])-signed(familiar['camera_y'])
        assert abs(dx)==28 and dy==-6,familiar
        capture(s,out,'familiar-perch')
    (out/'summary.json').write_text(json.dumps({
        'id':'G15','status':'PASS','method':'QEMU keyboard; read-only state',
        'checks':['burst skips track, records once, costs four energy including travel',
                  'stationary composition retained','local revisit begins at familiar perch'],
        'sha256_rom':hashlib.sha256((ROOT/'build/feather.gba').read_bytes()).hexdigest()
    },indent=2)+'\n')
    print('PASS G15: burst photo, exact energy, local familiar perch')
if __name__=='__main__':main()
