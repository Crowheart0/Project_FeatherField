from pathlib import Path
import sys,tempfile,struct,time
sys.path.insert(0,'scripts')
from upgrade_cases import Session,previous_disk,V3,title_load,import_slot,capture
with tempfile.TemporaryDirectory() as d:
    p=Path(d)/'fixture.ram'
    previous_disk(p)
    with p.open('r+b') as f:
        f.seek(V3+20)
        b=bytearray(f.read(0x78470))
        for i,v in [(31,0),(54,0),(92,4095),(105,4095)]:struct.pack_into('<I',b,112+4*i,v)
        h=2166136261
        for x in b:h=((h^x)*16777619)&0xffffffff
        f.seek(V3+16);f.write(struct.pack('<I',h));f.write(b)
    with Session('build/creative-review/crew',p) as s:
        title_load(s);import_slot(s,0)
        print(s.state()['reward_flags'],s.state()['crew'],s.state()['map_book'],flush=True)
        s.walk('right',3);s.walk('up',2);s.walk('right',4)
        time.sleep(.3);capture(s,'map-roster')
        s.tap_to_phase('a',14);time.sleep(.25);capture(s,'roster')
        print(s.state()['crew'],s.state()['phase'],flush=True)
