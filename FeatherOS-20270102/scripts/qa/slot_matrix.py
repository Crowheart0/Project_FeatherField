"""Additional non-destructive S01 keyboard regression, all four physical slots."""
from pathlib import Path
import sys,json,time,tempfile,hashlib
sys.path.insert(0,str(Path.cwd()/'scripts'))
from upgrade_cases import V3,STRIDE,title_load
from fieldbook_cases import menu,done
from qemu_session import Session
from device_audit import ready,capture,fresh_stats
from qa.device import snap

def digests(ram):
    with ram.open('rb') as file:
        file.seek(V3)
        return [hashlib.sha256(file.read(STRIDE)).hexdigest() for i in range(4)]

def row(s,index):
    for _ in range(4):
        if s.state()['menu_row']==index:return
        s.press('down')
    raise AssertionError('wrong slot row')

def again(s):
    s.press('down');s.press('a')
    s.until(lambda:s.state()['menu_screen']==1 and not s.state()['save_request'])

def check_idle(s):
    s.until(lambda:not s.state()['save_request'] and not s.state()['render_busy'])
    assert not fresh_stats(s)['fault']

def one(folder,ram,i):
    with Session(folder/'save',ram) as s:
        ready(s);s.start_field();menu(s,1);row(s,i);s.press('a');done(s)
        again(s);row(s,i);s.press('a')
        assert s.state()['menu_screen']==10
        snap(s);time.sleep(.25)
        for k in ('b','b','b'):s.press(k)
        assert s.state()['phase']==1
        s.observe()
        menu(s,1);row(s,i);s.press('a');s.press('ret');done(s)
        before=digests(ram)
        s.set_keys({'ret'},True)
        try:
            time.sleep(.13);snap(s,True);time.sleep(.52)
        finally:s.set_keys({'ret'},False)
        check_idle(s)
        st=s.state()
        assert st['menu_screen']==1 and st['menu_row']==i
        assert st[f'save_slots_{i}']&255==1 and (st[f'save_slots_{i}']>>31)
        s.press('ret');check_idle(s)
        assert digests(ram)==before
        assert s.state()['menu_screen']==1
        s.press('a');check_idle(s)
        assert s.state()['menu_screen']==10 and digests(ram)==before
        capture(s,'still-needs-confirm')
    assert digests(ram)==before
    with Session(folder/'load',ram) as s:
        title_load(s);row(s,i);s.press('a');done(s);s.tap_to_phase('a',1)
        check_idle(s);st=s.state()
        assert st['record_count']==1 and st['seen']==1 and st['score']>0
        assert digests(ram)==before
        return dict(slot=i+1,score=st['score'],records=st['record_count'],persistent_sha256=before)

if __name__=='__main__':
    assert __debug__
    out=Path(sys.argv[1]).resolve();out.mkdir(parents=True,exist_ok=False)
    results=[]
    with tempfile.TemporaryDirectory() as t:
        ram=Path(t)/'test.ram'
        for i in range(4):
            item=one(out/str(i+1),ram,i)
            if i:
                old=results[-1]['persistent_sha256']
                assert [n for n,(a,b) in enumerate(zip(old,item['persistent_sha256'])) if a!=b]==[i]
            results.append(item)
            (out/'proof.json').write_text(json.dumps(results,indent=2))
            print('PASS slot',i+1,'held Enter + F9, disk unchanged, recovery score',item['score'])
