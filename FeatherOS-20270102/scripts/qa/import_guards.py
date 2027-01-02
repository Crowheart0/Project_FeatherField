"""Exercise PAUSE→IMPORT on a disposable disk. Never edit the supplied seed."""
from pathlib import Path
import sys,json,time,tempfile,subprocess
sys.path.insert(0,str(Path.cwd()/'scripts'))
from qa.photo_import_boundaries import get,word,fnv,sha
from qa.device import snap
from upgrade_cases import title_load,V3,STRIDE
from qemu_session import Session
from device_audit import capture,fresh_stats
from build_stamp import artifacts,current
def read_bank(path,n=4):
    with path.open('rb') as h:
        h.seek(V3)
        return h.read(n*STRIDE)
def main():
    assert __debug__ and current(Path.cwd())
    seed,dest=map(Path,sys.argv[1:])
    dest.mkdir(parents=True,exist_ok=False)
    raw=read_bank(seed,1)
    assert len(raw)==STRIDE and get(raw,12)==0x135fe0e8 and get(raw,16)==fnv(raw[20:20+0x78470])
    flags=132+3548
    assert [get(raw,flags+4*i) for i in range(5)]==[1,1,1,0,1]
    items=[('valid',None,2),('bad check',None,3),('empty',None,0),('done and active',{3:1},3),
           ('ready alone',{0:0,1:0},3),('orphan choice',{0:0,2:0},3),('invalid hide',{4:4096},3),
           ('outside region',{0:4097},3)]
    result={'artifacts':artifacts(Path.cwd()),'cases':[],'qemu':subprocess.check_output(['qemu-system-arm','--version'],text=True).splitlines()[0]}
    for start in (0,4):
        with tempfile.TemporaryDirectory() as d:
            disk=Path(d)/'mixed.ram'
            with disk.open('xb') as h:
                h.truncate(128*1024**2);h.seek(V3)
                for label,change,_ in items[start:start+4]:
                    b=bytearray(raw)
                    if change:
                        for k,x in change.items():word(b,flags+4*k,x)
                        word(b,16,fnv(b[20:20+0x78470]))
                    if label=='empty':b=bytearray(STRIDE)
                    if label=='bad check':b[16]^=1
                    h.write(b)
            before=sha(read_bank(disk))
            with Session(dest/f'group-{start}',disk) as s:
                title_load(s)
                for i,(label,_,expected) in enumerate(items[start:start+4]):
                    if i:s.press('down')
                    st=s.state()
                    code=st[f'save_slots_{i}']
                    assert st['menu_row']==i and st['menu_screen']==2 and code==expected,(label,st['menu_row'],code)
                    if code==2:
                        s.press('a');s.until(lambda:s.state()['menu_screen']==9)
                    snap(s);time.sleep(.23);s.press('b')
                    if code==2:assert s.state()['menu_screen']==2
                    snap(s,True);s.until(lambda:s.state()['menu_screen']==2 and not s.state()['save_request'])
                    time.sleep(.4);back=s.state()
                    assert back['phase']==13 and back['menu_row']==i
                    assert back[f'save_slots_{i}']==code and not back['request_on'] and not back['quit_after_save']
                    assert sha(read_bank(disk))==before and not fresh_stats(s)['fault']
                    capture(s,f'resumed-{i}')
                    result['cases'].append(dict(name=label,expected=expected,actual=code,menu=back['menu_screen'],sha256=before))
                    (dest/'results.json').write_text(json.dumps(result,indent=2))
                    print('PASS',label,code)
            assert sha(read_bank(disk))==before
    assert read_bank(seed,1)==raw
if __name__=='__main__':main()
