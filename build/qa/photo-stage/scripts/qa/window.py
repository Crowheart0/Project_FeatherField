"""Real GTK backend, private X11 display for repeatable key and window-focus tests."""
import ctypes as C,os,subprocess,sys,time,json,re,hashlib
from pathlib import Path
from unittest.mock import patch
from run import ROOT,command
from qemu_session import Session
from device_audit import ready,fresh_stats
from PIL import Image

def run(n,out):
    env=dict(os.environ,GDK_BACKEND='x11',PYTHONPATH=str(ROOT/'scripts'))
    p=subprocess.run(['xvfb-run','-a','-s','-screen 0 1000x780x24 -nolisten tcp',sys.executable,'-m','qa.window',str(n),str(out)],env=env,cwd=ROOT,capture_output=True,text=True,timeout=240)
    (out/'x11.log').write_text(p.stdout+p.stderr)
    if p.returncode:raise AssertionError((p.stdout+p.stderr)[-800:])
    return json.loads(p.stdout.splitlines()[-1])
def focus(out):return run(30,out)
def frames(out):return run(37,out)

def gtk():
    lib=C.CDLL('libX11.so.6')
    lib.XOpenDisplay.restype=C.c_void_p
    d=C.c_void_p(lib.XOpenDisplay(None))
    assert d
    tree=subprocess.check_output(['xwininfo','-root','-tree'],text=True)
    matches=re.findall(r'(0x[0-9a-f]+) "QEMU[^"]*".*? (\d+)x(\d+)\+',tree,re.I)
    assert matches,tree
    win=int(max(matches,key=lambda m:int(m[1])*int(m[2]))[0],16)
    def select(w=win):
        lib.XSetInputFocus(d,w,2,0);lib.XSync(d,0);time.sleep(.14)
    def key(code,down):
        C.CDLL('libXtst.so.6').XTestFakeKeyEvent(d,code,down,0);lib.XSync(d,0);time.sleep(.18)
    select()
    return select,key

def keys(s):
    ready(s)
    select,key=gtk()
    obs=[]
    for family in [('a','z','spc'),('b','x'),('left','right')]:
        for k in family:s.set_keys({k},True)
        assert fresh_stats(s)['kmask'] or fresh_stats(s)['kmask']
        for k in family:
            s.set_keys({k},False);time.sleep(.12);obs.append(fresh_stats(s)['kmask'])
        assert not obs[-1] and all(obs[-len(family):-1]),obs
    key(113,1);down=fresh_stats(s)['kmask']
    select(1);key(113,0);select()
    after=fresh_stats(s)['kmask']
    if after:key(113,1);key(113,0)
    assert down and not after,(down,after)
    for k in ['f5','esc','f9']:
        s.set_keys({'left'},True);time.sleep(.25);s.key(k,100);time.sleep(.25)
        s.set_keys({'left'},False);time.sleep(.2)
        s.until(lambda:not s.stats()['kmask'])
    return dict(summary='GTK 焦点移出、移入，别名交叉、相反方向、暂停及快照释放均归零',masks=obs,focus=[down,after])

def pictures(s):
    from qa.device import sail
    ready(s);gtk()
    values={}
    def series(name,keys):
        before=s.stats().get('frames')
        marks=set()
        for k in keys:
            if k:s.key(k,100)
            for index in range(6):
                image=s.runtime/'frame.ppm'
                s.qmp('screendump',filename=str(image))
                with Image.open(image) as im:
                    crop=im.crop((20,36,620,436))
                    assert len(crop.getcolors(100000) or [])>4,(name,index)
                    marks.add(hashlib.sha256(crop.tobytes()).hexdigest())
                    if index==5:crop.save(s.folder/(name+'-'+str(k)+'.png'))
                time.sleep(.038)
        values[name]=[len(marks),before,s.stats().get('frames')]
        assert len(marks)>=2,values
    s.tap_to_phase('ret',7);s.tap_to_phase('x',10)
    series('route',['right','left']);s.tap_to_phase('b',7)
    s.tap_to_phase('ret',9);series('badges',['right','left']);s.tap_to_phase('b',7)
    s.tap_to_phase('a',8);series('guide',['a','a','down','up']);s.tap_to_phase('ret',1)
    s.observe();s.tap_to_phase('tab',3);s.tap_to_phase('up',23)
    series('book',['down','down','down','down','down'])
    with Session(s.folder/'sea') as sea:
        sail(sea);s=sea;gtk()
        series('sea',['right','right','left'])
    return dict(_status='PARTIAL',summary='GTK 后端连续采样路线、徽章、对话、手记和海面，未逐帧验证展览与显示器扫描撕裂',samples=values)

if __name__=='__main__':
    with patch('qemu_session.command',lambda **kw:command(**{**kw,'display':'gtk,gl=off'})):
        with Session(Path(sys.argv[2])) as s:print(json.dumps((keys if sys.argv[1]=='30' else pictures)(s)))
