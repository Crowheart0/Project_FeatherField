from pathlib import Path
import re,time,sys,json,shutil,hashlib,tempfile,traceback
sys.path.insert(0,str(Path.cwd()/'scripts'))
from device_audit import ready,capture
from qemu_session import Session
from qa.journey import route_data
from upgrade_cases import title_load
from fieldbook_cases import done
from qa.camera import album
out=Path(sys.argv[1]);out.mkdir(exist_ok=False)
proof={}
layout=(Path('build')/'photo_layout.h').read_text()
offset=int(re.search(r'PHOTO_DEST_OFFSET (0x\w+)u',layout)[1],16)
row=route_data(out)[11]
def keep(s,tag):
    capture(s,tag)
    st=s.state()
    obj={k:st.get(k) for k in 'phase habitat selection day focus_pos focus_stage follow_left focus_misses seen airborne assist score boss_mask message favorite pinned_points photo_mode album_cursor photo_detail last_points'.split()}
    for slot in ('pinned','last','print_38_3'):
        obj[slot]=[st[slot+'_'+field] for field in ('meta','points','scene')]
    proof[tag]=obj
    print(tag,'phase',obj['phase'],'seen',obj['seen'],'boss',obj['boss_mask'],'misses',obj['focus_misses'],'air',obj['airborne'],'score',obj['score'])
    (out/'proof.json').write_text(json.dumps(proof,indent=2))
def boss(fly):
    tag='flight' if fly else 'perched'
    with Session(out/tag) as s:
        ready(s);s.press('up');s.tap_to_phase('a',10)
        for _ in range(13):
            if s.state()['route_cursor']==11:break
            s.press('left')
        s.tap_to_phase('a',7);s.tap_to_phase('a',8);s.tap_to_phase('ret',1)
        assert s.state()['region']==11
        for k in ['b','b','right','down','down']:s.press(k)
        assert s.state()['day']==3 and s.state()['selection']==2
        if s.start_watch(140,wanted=6 if fly else 4)==6:
            time.sleep(.27);s.frame_bird()
        time.sleep(.24)
        for stage in (0,1):
            center=row[108+5*6+2*2+stage]
            print('gold',stage,center)
            if stage==1:
                time.sleep(.38);keep(s,tag+'-label')
            deadline=time.monotonic()+18
            while time.monotonic()<deadline:
                st=s.state()
                assert st['phase']==4 and st['focus_stage']==stage
                if center<=st['focus_pos']<center+2:
                    s.key('z',80)
                    s.until(lambda:s.state()['phase']!=4 or s.state()['focus_stage']!=stage,timeout=3)
                    time.sleep(.16);break
                time.sleep(.01)
        s.until(lambda:s.state()['phase']==1);time.sleep(.5)
        keep(s,tag+'-after')
        s.press('a');time.sleep(.25);keep(s,tag+'-again')
def planes(s):
    st=s.state();file=s.runtime/'sea.raw'
    s.qmp('pmemsave',val=s.state_address+offset,size=4608*12,filename=str(file))
    a=file.read_bytes()
    return [hashlib.sha256(a[n*4608:n*4608+4608]).hexdigest() for n in range(12)]
def chord(pair):
    tag='keys-'+'-'.join(pair)
    with tempfile.TemporaryDirectory() as d:
        disk=Path(d)/'test.ram';shutil.copyfile(sys.argv[2],disk)
        with Session(out/tag,disk) as s:
            title_load(s);s.press('down');s.press('a');done(s);s.tap_to_phase('a',7)
            album(s);s.press('ret');s.press('tab');s.press('a')
            s.until(lambda:s.state()['favorite']==39 and not s.state()['render_busy'])
            s.press('b')
            if 'b' in pair:s.press('ret')
            a=planes(s);assert a[11]==a[9]!=a[8]
            keep(s,tag+'-before')
            s.qmp('input-send-event',events=[dict(type='key',data=dict(down=True,key=dict(type='qcode',data=k))) for k in pair])
            time.sleep(.19);s.set_keys(set(pair),False);time.sleep(.7)
            b=planes(s);keep(s,tag+'-after')
            pre,post=proof[tag+'-before'],proof[tag+'-after']
            assert pre['pinned']==pre['last']!=pre['print_38_3'] and pre['favorite']==39
            assert pre['last']==post['last'] and pre['print_38_3']==post['print_38_3']
            assert a[:11]==b[:11], 'an album command modified an original photograph'
            # PL050 presents two edges. On the BEST page, A can repin BEST before B closes it.
            target='unpin' if post['favorite']==0 else 'latest' if post['pinned']==pre['last'] else 'best'
            assert post['favorite'] in (0,39)
            if target=='unpin':assert post['pinned']==[0,0,0]
            if target=='best':
                assert pair==['a','b'] and pre['photo_detail']==1 and pre['photo_mode']==0
                assert not post['photo_detail'] and post['pinned']==pre['print_38_3']
            proof[tag]=dict(best=a[8],latest=a[9],pin_after=b[11],target=target,
                inconsistent=b[11]!=(a[8] if target=='best' else a[9]))
            print(tag,proof[tag]['inconsistent'])
            (out/'proof.json').write_text(json.dumps(proof,indent=2))
todo=[(boss,False),(boss,True)]
if len(sys.argv)>2:todo.extend([(chord,['tab','a']),(chord,['a','tab']),(chord,['b','a']),(chord,['a','b'])])
for f,params in todo:
    try:f(params)
    except Exception as ex:
        traceback.print_exc(limit=2);proof[str(params)+'-error']=str(ex)[:140]
(out/'proof.json').write_text(json.dumps(proof,indent=2))

assert not any(k.endswith('-error') for k in proof)
for mode in ['perched','flight']:
 after=proof[mode+'-after']
 assert after['score']==11 and after['seen']==32 and after['boss_mask']==(2048 if mode=='flight' else 0)
if len(sys.argv)>2:
 for _,pair in todo[2:]:
    row=proof['keys-'+'-'.join(pair)]
    assert not row['inconsistent'] and row['best']!=row['latest']
    assert row['pin_after']==row['best' if row['target']=='best' else 'latest']
print('PASS',len(todo),'interaction paths')
