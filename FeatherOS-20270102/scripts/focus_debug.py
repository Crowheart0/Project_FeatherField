#!/usr/bin/env python3
import time
from qemu_session import ROOT, Session
out=ROOT/'build/focus-debug';out.mkdir(exist_ok=True)
with Session(out) as s:
    s.until(lambda:s.stats().get('phase')==0)
    s.start_field()
    print('field phase', s.state()['phase'], 'hab', s.state()['habitat'], 'sel', s.state()['selection'], flush=True)
    s.key('z',1500)
    s.until(lambda:s.state()['phase'] in (4,6,16))
    st=s.state()
    bx=st['bird_x']
    if bx>=2**31: bx-=2**32
    print('after z1: phase', st['phase'], 'bird_x', bx, 'bird_y', st['bird_y'], 'cam', st['camera_x'], flush=True)
    s.center_bird()
    st=s.state(); cx=st['camera_x']
    if cx>=2**31: cx-=2**32
    print('after center: cam', cx, 'phase', st['phase'], flush=True)
    s.key('z',1500)
    try:
        s.until(lambda:s.state()['phase'] in (4,6))
        print('after z2: phase', s.state()['phase'], flush=True)
    except Exception as e:
        st=s.state()
        print('Z2 TIMEOUT phase', st['phase'], 'cam', st['camera_x'], flush=True)
        raise
