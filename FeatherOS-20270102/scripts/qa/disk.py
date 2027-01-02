"""Application-level storage tests. No production disk is opened."""
import os,json,struct,tempfile,time,socket,resource,subprocess,sys,shutil
from pathlib import Path
from contextlib import closing
from unittest.mock import patch
from qemu_session import Session,ROOT
from device_audit import ready,capture
from fieldbook_cases import menu,done
from upgrade_cases import title_load,import_slot,MAGIC,V2,V3,STRIDE
from recovery_cases import watch_write,test_launch
from run import acquire_ram_lock,release_ram_lock
VERSIONS=[2,20,0x66d67f18,0x966502b7,0x634957c9,0x53d805fd,0xb5d800e8,0x78cc0609]

def disk(file,entries):
    with file.open('wb') as f:
        f.truncate(128<<20)
        for slot,(v,talk,gifts) in enumerate(entries):
            data=bytearray(0x78470)
            struct.pack_into('<I',data,88,0x80000)
            fields={0:0x46454154,1:13,4:9,5:1,32:11,51:4095,58:0x924,
                    87:talk,88:1,92:gifts,96:7,98:3,99:256+slot}
            if v==2:fields.update({83:talk,84:1,87:gifts,88:0,92:0,93:3,94:256+slot,98:0,99:0})
            for i,val in fields.items():struct.pack_into('<I',data,112+4*i,val)
            if v in (2,20):
                f.seek(V2+slot*0x70000);f.write(struct.pack('<II',MAGIC,2));f.write(data[:1300])
            else:
                h=2166136261
                for byte in data:h=((h^byte)*16777619)&0xffffffff
                f.seek(V3+slot*STRIDE);f.write(struct.pack('<5I',MAGIC,3,len(data),v,h));f.write(data)

def report(s):
    s.tap_to_phase('tab',3);s.tap_to_phase('up',23)
    s.press('down');s.press('down')
    assert s.state()['book_page']==2

def q1(out):
    checks=0
    entries=[(v,t,g) for v in VERSIONS for t,g in [(0,0),(0x155,0x2aa),(4095,4095)]]
    with tempfile.TemporaryDirectory() as tmp:
        for start in range(0,len(entries),4):
            path=Path(tmp)/'versions.ram'
            batch=entries[start:start+4]
            disk(path,batch)
            with Session(out/str(start),path) as s:
                title_load(s)
                for i,(ver,t,g) in enumerate(batch):
                    if i:menu(s,2)
                    import_slot(s,i);report(s)
                    state=s.state();capture(s,str(i))
                    actual=[state['friends_'+str(j)] for j in range(12)]
                    assert actual==[((t>>j)&1)|(((g>>j)&1)<<1) for j in range(12)],(ver,t,g,actual)
                    checks+=12;s.tap_to_phase('b',3);s.tap_to_phase('b',7)
    return dict(summary=f'两种 v2 布局和六种 v3 卡带，空、部分、全量共 {checks} 站核对',versions=VERSIONS)

def q2(out):
    with tempfile.TemporaryDirectory() as tmp:
        p=Path(tmp)/'old.ram'
        disk(p,[(0x53d805fd,1,1)])
        with Session(out/'import',p) as s:
            title_load(s);import_slot(s,0)
            assert s.state()['friends_0']==3
            menu(s,1);s.press('down');s.press('a');done(s)
        with Session(out/'resume',p) as s:
            title_load(s);s.press('down');s.press('a');done(s);s.tap_to_phase('a',7)
            assert s.state()['friends_0']==3
            menu(s,2);import_slot(s,0)
            s.tap_to_phase('a',8)
            for _ in range(5):s.press('a')
            s.tap_to_phase('tab',1)
            assert s.state()['reminder']==1
            s.observe()
            st=s.state()
            assert st['friends_0']==7 and not st['reminder'] and st['reward_flags']==1
            for _ in range(2):
                report(s);s.tap_to_phase('b',3);s.tap_to_phase('tab',1)
            last=s.state()
            for k in ('reward_flags','gift_ping','badges','badge_ping','friends_0','record_count'):
                assert last[k]==st[k]
    return dict(summary='导入后另存、重启、重载与再次导入，关系 3→7，重复开关手记未重复发奖',badges=last['badges'])

def bank(path):
    with path.open('rb') as f:
        f.seek(V3);return [f.read(STRIDE) for _ in range(4)]

def q3(out):
    results={}
    with tempfile.TemporaryDirectory() as d:
        ram=Path(d)/'quit.ram'
        with Session(out,ram) as s:
            def cancel(tag):
                st=s.state();slots=bank(ram)
                s.tap_to_phase('esc',13);s.until(lambda:s.state()['menu_screen']==0)
                s.press('up');s.press('a');s.until(lambda:s.state()['menu_screen']==12)
                s.tap_to_phase('b',1)
                keys=['score','energy','reminder','reminder_map','record_count','favorite','gender','hat','hair','shirt','pants','seen']
                keys+=[k for k in st if k.startswith(('photo_','origin_','behavior_'))]
                assert all(st[k]==s.state()[k] for k in keys) and slots==bank(ram)
                results[tag]=[st[k] for k in keys[:7]]
            ready(s);s.start_field()
            s.tap_to_phase('esc',13)
            for _ in range(3):s.press('down')
            s.tap_to_phase('a',11);before=s.state()['gender'];s.press('right')
            s.tap_to_phase('a',13);s.tap_to_phase('b',1)
            assert s.state()['gender']!=before
            cancel('outfit')
            s.observe();s.press('down');s.observe();cancel('two')
            menu(s,1);s.press('a');done(s);s.tap_to_phase('a',1);cancel('saved')
            s.tap_to_phase('tab',3);s.tap_to_phase('up',23);s.press('a');s.tap_to_phase('b',3);s.tap_to_phase('tab',1)
            assert s.state()['favorite'];cancel('pin')
    return dict(summary='四种取消退出均保持记录与槽位不变',cases=results)

def q4(out):
    with tempfile.TemporaryDirectory() as tmp:
        p=Path(tmp)/'test.ram'
        with Session(out/'seeds',p) as s:
            ready(s);s.start_field()
            for i in range(4):
                if i:s.press('down' if i!=3 else 'right')
                menu(s,1)
                for _ in range(i):s.press('down')
                s.press('a');done(s);s.tap_to_phase('a',1)
        original=bank(p)
        assert len(set(original))==4
        flags=[]
        for offset in [4,0x40000,None]:
            with p.open('r+b') as f:f.seek(V3);f.write(b''.join(original))
            sock=Path(tmp)/str(offset)
            extra=[] if offset is None else ['-gdb',f'unix:{sock},server=on,wait=off']
            with Session(out/('write'+str(offset)),p,extra=extra) as s:
                ready(s);s.start_field();s.press('right')
                menu(s,1);s.press('down');s.press('a')
                s.until(lambda:s.state()['menu_screen']==10)
                if offset is not None:
                    with closing(socket.socket(socket.AF_UNIX)) as client:
                        s.qmp('stop');client.connect(str(sock));watch_write(client,V3+STRIDE+offset)
                        s.qmp('cont');s.key('ret',90)
                        s.until(lambda:s.qmp('query-status')['status']=='debug')
                else:
                    s.press('ret');done(s)
            slots=bank(p)
            assert all(slots[i]==original[i] for i in [0,2,3])
            assert struct.unpack_from('<I',slots[1])[0]==(0 if offset else MAGIC)
            if offset==4:assert slots[1][8:]==original[1][8:]
            if offset==0x40000:assert slots[1][offset+1:]==original[1][offset+1:]
            with Session(out/('restart'+str(offset)),p) as s:
                title_load(s);flag=s.state()['save_slots_1'];flags.append(flag)
                s.press('down');s.press('a')
                if offset:
                    assert flag==3;s.until(lambda:s.state()['save_result']==1)
                else:
                    assert flag>>31;done(s);s.tap_to_phase('a',1);assert s.state()['habitat']==1
    return dict(summary='标记失效、复制中、写完三次重启，其他三槽字节完全一致',slots=flags)

def q5(out):
    observations={}
    def record(cid,ok,exp,actual):
        assert ok,actual
        observations[cid]=actual
    test_launch(out/'locks',record)
    with tempfile.TemporaryDirectory() as tmp:
        root=Path(tmp)
        for tag in ['with space','with,comma']:
            p=root/(tag+'.ram')
            try:
                with Session(out/tag,p) as s:ready(s)
                observations[tag]=p.stat().st_size==128<<20
            except RuntimeError as e:observations[tag]=str(e)[-170:]
        ro=root/'readonly';ro.mkdir();ro.chmod(0o555)
        try:
            try:fd=acquire_ram_lock(ro/'file')
            except RuntimeError:observations['read_only']=True
            else:release_ram_lock(fd);observations['read_only']=False
        finally:ro.chmod(0o755)
        with patch('run.shutil.disk_usage',return_value=type('Stat',(),{'free':(128<<20)-1})):
            try:fd=acquire_ram_lock(root/'low')
            except RuntimeError as e:observations['mock_space']='not enough' in str(e)
            else:release_ram_lock(fd);observations['mock_space']=False
        def limit():resource.setrlimit(resource.RLIMIT_FSIZE,(65536,65536))
        args=[sys.executable,'scripts/run.py','--ram',str(root/'cap.ram'),'--display','none','--audio','none']
        limited=subprocess.run(args,cwd=ROOT,capture_output=True,preexec_fn=limit,timeout=10)
        observations['quota']=limited.returncode!=0 and bool(limited.stderr)
        crash=root/'crash.ram';args[3]=str(crash)
        with subprocess.Popen(args,cwd=ROOT,stdout=subprocess.PIPE,stderr=subprocess.STDOUT) as proc:
            try:
                for _ in range(100):
                    if crash.exists() and crash.stat().st_size>=128<<20:break
                    time.sleep(.05)
                assert proc.poll() is None and crash.exists()
            finally:proc.kill();proc.wait()
        with Session(out/'recover',crash) as s:ready(s)
        observations['reopen']=True
    bad=[k for k,v in observations.items() if k!='RES-02' and v is not True]
    return dict(_status='FAIL' if bad else 'PASS',summary='异常项 '+str(bad) if bad else '全部资源异常按预期处理',checks=observations)
