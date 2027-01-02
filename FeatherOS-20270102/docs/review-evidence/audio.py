"""Observe actual kernel switches and make/break behavior in QEMU on scratch RAM."""
from pathlib import Path
import json,struct,sys,tempfile,time
sys.path.insert(0,'scripts')
from qemu_session import Session
from device_audit import ready,fresh_stats
from upgrade_cases import previous_disk,import_slot,V3
from fieldbook_cases import dock
out=Path(__file__).resolve().parent
values={}
def note(s,tag):
    stats=fresh_stats(s)
    values[tag]={k:stats[k] for k in ('phase','track','switches','playing','fault','audio')}
    print(tag,values[tag],flush=True)
def repeated(s,key,event):
    seq=[]
    for down in (True,True,True,False):
        s.set_keys({key},down)
        time.sleep(.18)
        seq.append(s.log().count(event))
    values[key]=seq
with tempfile.TemporaryDirectory() as folder:
    path=Path(folder)/'team.ram'
    previous_disk(path)
    with path.open('r+b') as f:
        f.seek(V3+20);data=bytearray(f.read(0x78470))
        for i,v in [(31,0),(54,0),(92,4095),(105,4095)]:struct.pack_into('<I',data,112+4*i,v)
        h=2166136261
        for b in data:h=((h^b)*16777619)&0xffffffff
        f.seek(V3+16);f.write(struct.pack('<I',h));f.write(data)
    with Session('build/postbook-review/audio',path) as s:
        ready(s);note(s,'title')
        s.press('down');s.tap_to_phase('a',13)
        s.until(lambda:s.state()['menu_screen']==2)
        note(s,'load');s.tap_to_phase('b',0);note(s,'cancel')
        s.tap_to_phase('a',13);s.until(lambda:s.state()['menu_screen']==2)
        import_slot(s,0);note(s,'map');dock(s)
        s.tap_to_phase('a',14);note(s,'port')
        s.tap_to_phase('tab',24);note(s,'team')
        s.tap_to_phase('b',14);note(s,'back')
        for key,event in [('p','EVENT MUSIC'),('m','EVENT SOUND EFFECTS'),('f5','EVENT SNAPSHOT SAVED'),('f9','EVENT SNAPSHOT RESTORED'),('f10','EVENT MONITOR')]:
            repeated(s,key,event)
        note(s,'end')
(out/'audio.json').write_text(json.dumps(values,indent=2)+'\n')
