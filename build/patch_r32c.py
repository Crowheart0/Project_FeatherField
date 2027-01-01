"""Round 32: add step markers inside test_exploration for diagnosis."""
from pathlib import Path

p = Path("scripts/test.py")
t = p.read_text(encoding="utf-8")

pairs = [
    ("    sequence=['up','up','down','down','left','left','right','right','a','a','b','b']\n    earned=",
     "    print('[STEP] badges open',s.state()['phase'],flush=True)\n    sequence=['up','up','down','down','left','left','right','right','a','a','b','b']\n    earned="),
    ("    enabled=s.state()\n    s.tap_to_phase('x',7)",
     "    enabled=s.state()\n    print('[STEP] cheat enabled',enabled['assist'],flush=True)\n    s.tap_to_phase('x',7)\n    print('[STEP] back on map',flush=True)"),
    ("    switches=s.stats()['switches']\n    tracks=[]",
     "    switches=s.stats()['switches']\n    print('[STEP] track',s.stats()['track'],'switches',switches,flush=True)\n    tracks=[]"),
    ("    for map_id in [1,3,6,9]:\n        s.travel(map_id)",
     "    for map_id in [1,3,6,9]:\n        print('[STEP] travel',map_id,flush=True)\n        s.travel(map_id)\n        print('[STEP] arrived',map_id,s.stats()['track'],flush=True)"),
    ("    s.key('p',120);s.until(lambda:s.stats()['playing']==0)\n    s.key('f9',120)",
     "    print('[STEP] muting',flush=True)\n    s.key('p',120);s.until(lambda:s.stats()['playing']==0)\n    print('[STEP] muted; restoring snapshot',flush=True)\n    s.key('f9',120)"),
    ("    pos=s.stats()['trackpos']",
     "    print('[STEP] restored playing',s.stats()['playing'],'track',s.stats()['track'],flush=True)\n    pos=s.stats()['trackpos']"),
]

for old, new in pairs:
    assert old in t, old[:40]
    t = t.replace(old, new, 1)

p.write_text(t, encoding="utf-8")
print("markers installed")
