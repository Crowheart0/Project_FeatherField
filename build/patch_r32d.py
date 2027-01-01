"""Round 32: align REGION-AUDIO with the 1-based track formula (lake=1)."""
from pathlib import Path
import re

p = Path("scripts/test.py")
t = p.read_text(encoding="utf-8")

start = t.index("    tracks=[]\n    for map_id in [1,3,6,9]:")
end = t.index("    print('[STEP] muting'", start)
block = """    tracks=[]
    for map_id in [1,3,6,9]:
        print('[STEP] travel',map_id,flush=True)
        s.travel(map_id)
        target=1+map_id//3                      # maps 0-2 share the lake track, then one per region
        s.until(lambda:s.stats().get('track')==target)
        tracks.append(s.stats()['track'])
        if map_id==3:
            n=s.log().count('EVENT SNAPSHOT SAVED')
            s.key('f5',100);s.until(lambda:s.log().count('EVENT SNAPSHOT SAVED')>n)
"""
t = t[:start] + block + t[end:]

t = t.replace("    s.until(lambda:s.stats()['track']==1 and s.state()['map_book']==3)",
              "    s.until(lambda:s.stats()['track']==2 and s.state()['map_book']==3)", 1)
t = t.replace("record('REGION-AUDIO-01',tracks==[0,1,2,3],'four tracks, same-area continuity, muted position frozen after restore',str(tracks))",
              "record('REGION-AUDIO-01',tracks==[1,2,3,4],'four tracks, same-area continuity, muted position frozen after restore',str(tracks))", 1)

p.write_text(t, encoding="utf-8")
print("region audio expectations aligned")
