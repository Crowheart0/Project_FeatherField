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
    def client(path):
        # Xvfb runs at 24 bits. Read the window itself, including GTK chrome.
        width,height=next((int(w),int(h)) for ident,w,h in matches if int(ident,16)==win)
        lib.XGetImage.restype=C.c_void_p
        class Pixmap(C.Structure):
            _fields_=[('width',C.c_int),('height',C.c_int),('xoffset',C.c_int),('format',C.c_int),
                      ('data',C.c_void_p),('byte_order',C.c_int),('unit',C.c_int),('bit_order',C.c_int),
                      ('pad',C.c_int),('depth',C.c_int),('stride',C.c_int),('bpp',C.c_int)]
        ptr=C.c_void_p(lib.XGetImage(d,win,0,0,width,height,C.c_ulong(-1),2))
        assert ptr
        try:
            data=Pixmap.from_address(ptr.value)
            assert data.bpp==32 and width>=640 and height>=480
            raw=C.string_at(data.data,data.stride*height)
            gui=Image.frombytes('RGB',(width,height),raw,'raw','BGRX',data.stride)
            gui.save(path)
            return gui
        finally:lib.XDestroyImage(ptr)
    return select,key,client

def keys(s):
    ready(s)
    select,key,_=gtk()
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

def lcd_probe(folder):
    # Compile an observation-only display driver. Compare each scaled pixel
    # against the immutable GBA source just before publishing the PL110 base.
    import ast
    hook='    front_buffer^=1;'
    driver=(ROOT/'src/kernel/drivers.c').read_text()
    assert driver.count(hook)==1
    driver=driver.replace(hook,r"""
    unsigned errors=0,ink=0,colour=0;
    for(unsigned y=0;y<400;y++){
        unsigned sy=(y*2+1)/5;
        const uint32_t *row=framebuffer[front_buffer^1]+(36+y)*640+20;
        for(unsigned x=0;x<600;x++){
            unsigned sx=(x*2+1)/5;
            unsigned off=2*(sx+240*sy);
            unsigned sample=present_pixels[off]+256u*present_pixels[off+1];
            unsigned rgb=(sample%32)*524288+((sample/32)%32)*2048+((sample/1024)%32)*8;
            errors+=row[x]!=rgb;
            if(!x && !y)colour=rgb;
            ink+=rgb!=colour;
        }
    }
    uart_puts(!errors && ink>100?"QA LCD OK\n":"QA LCD BAD\n");
    uart_puts("QA PRESENT ");uart_num(present_seq);uart_puts("\n");
"""+hook)
    file=Path(folder)/'drivers.c';file.write_text(driver)
    spec=ast.parse((ROOT/'scripts/build.py').read_text())
    src=next(ast.literal_eval(i.value) for i in ast.walk(spec) if isinstance(i,ast.Assign) and getattr(i.targets[0],'id','')=='src')
    src[src.index('src/kernel/drivers.c')]=str(file)
    elf=str(file.with_suffix('.elf'))
    subprocess.run(['arm-none-eabi-gcc','-mcpu=arm926ej-s','-marm','-O2','-std=c99','-ffreestanding','-fno-builtin',
          '-Wall','-Wextra','-Werror','-DGAME_RULES_KERNEL','-Isrc/gba','-Isrc/kernel','-Ibuild','-Isrc/game',
          '-nostdlib','-Wl,-z,noexecstack','-Wl,-T,src/kernel/link.ld',*src,'-lgcc','-o',elf],cwd=ROOT,check=True)
    return elf

def pictures(s):
    from qa.device import sail
    import tempfile,struct
    from upgrade_cases import previous_disk,V3,title_load,import_slot
    ready(s);client=gtk()[2]
    values={}
    root=s.folder
    def series(name,keys):
        before=s.stats().get('frames')
        marks=set()
        transitions=[]
        def published(cursor):
            st=s.state()
            if st['phase']!=10 or st['route_cursor']!=cursor or st['render_busy'] or not st['render_seq']:
                return False
            return ('QA PRESENT %d\n'%st['render_seq']) in s.log()
        if name=='route':
            cursor=s.state()['map_book']
            s.until(lambda:published(cursor),timeout=12)
        for k in keys:
            if name=='route':
                start=s.state()
                s.key(k,100)
                cursor=(cursor+(1 if k=='right' else -1))%13
                s.until(lambda:published(cursor),timeout=12)
                end=s.state()
                assert end['input_count']!=start['input_count'] and end['render_seq']!=start['render_seq']
                transitions.append([start['route_cursor'],cursor,start['render_seq'],end['render_seq']])
            elif k:s.key(k,100)
            for index in range(6):
                image=s.runtime/'frame.ppm'
                s.qmp('screendump',filename=str(image))
                with Image.open(image) as im:
                    crop=im.crop((20,36,620,436))
                    assert len(crop.getcolors(100000) or [])>4,(name,index)
                    marks.add(hashlib.sha256(crop.tobytes()).hexdigest())
                    if index==5:crop.save(s.folder/(name+'-'+str(k)+'.png'))
                time.sleep(.038)
        gui=client(s.folder/(name+'-gtk.png'))
        colours=gui.crop((60,100,570,400)).getcolors(100000)
        assert colours and len(colours)>4
        log=s.log()
        assert 'QA LCD BAD' not in log and log.count('QA LCD OK')>0
        values[name]=dict(distinct=len(marks),before=before,after=s.stats().get('frames'),gtk_colours=len(colours),publications=log.count('QA LCD OK'))
        if transitions:values[name]['transitions']=transitions
        assert len(marks)>=2,values
    s.tap_to_phase('ret',7);s.tap_to_phase('x',10)
    series('route',['right','left']);s.tap_to_phase('b',7)
    s.tap_to_phase('ret',9);series('badges',['right','left']);s.tap_to_phase('b',7)
    s.tap_to_phase('a',8);series('guide',['a','a','down','up']);s.tap_to_phase('ret',1)
    s.observe();s.tap_to_phase('tab',3);s.tap_to_phase('up',23)
    series('book',['down','down','down','down','down'])
    with Session(root/'sea') as sea:
        sail(sea);s=sea;client=gtk()[2]
        series('sea',['right','right','left'])
    with tempfile.TemporaryDirectory() as d:
        disk=Path(d)/'finale.ram'
        previous_disk(disk)
        with disk.open('r+b') as f:
            f.seek(V3+20);data=bytearray(f.read(0x78470))
            for word,value in [(51,2047),(36,0xffffffff),(49,510)]:
                struct.pack_into('<I',data,112+4*word,value)
            h=2166136261
            for b in data:h=((h^b)*16777619)&0xffffffff
            f.seek(V3+16);f.write(struct.pack('<I',h));f.write(data)
        with Session(root/'show',disk) as s:
            title_load(s);client=gtk()[2];import_slot(s,0)
            s.tap_to_phase('a',8);s.tap_to_phase('ret',1);s.observe()
            s.tap_to_phase('tab',3);s.press('b')
            s.until(lambda:s.state()['phase']==20)
            series('exhibit',[None,None,None])
            s.until(lambda:s.state()['phase']==7)
    return dict(summary='六场景逐帧核对 PL110 提交前的 600×400 像素与 GBA 快照，另取 GTK 客户区实图。范围限于虚拟显示设备。',samples=values)

if __name__=='__main__':
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        probe=lcd_probe(tmp) if sys.argv[1]=='37' else None
        def launch(**kw):
            args=command(**{**kw,'display':'gtk,gl=off'})
            if probe:args[args.index('-kernel')+1]=probe
            return args
        with patch('qemu_session.command',launch):
            root=Path(sys.argv[2])
            with Session(root) as s:result=(keys if sys.argv[1]=='30' else pictures)(s)
            if probe:
                result['total']=0
                for path in (root,root/'sea',root/'show'):
                    log=(path/'serial.log').read_text(errors='replace')
                    assert 'QA LCD BAD' not in log and 'QA LCD OK' in log
                    result['total']+=log.count('QA LCD OK')
            print(json.dumps(result))
