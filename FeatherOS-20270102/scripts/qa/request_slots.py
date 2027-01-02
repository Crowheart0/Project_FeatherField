#!/usr/bin/env python3
"""Run after build.py: python3 -B scripts/qa/request_slots.py NEW_FOLDER [--case T10].

T09 and T10 boot the unmodified player kernel and cartridge, with only QMP
key events and read-only state inspection. T08 is explicitly a separate
diagnostic ARM fixture. Every case uses its own newly created RAM file.
"""
import argparse
import ast
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT/'scripts'))
from qa.story_check import Session, ready, press, check, pic, title_load, done, fresh_stats
from qa.slot_matrix import digests, row, menu, snap
from qa.journey import route_data, photograph

KEYS = ('phase map_book region bond_page bond_choice book_region book_page request_on '
        'request_alt request_ready request_done hide_found friends_0 friends_2 friends_3 '
        'record_count reward_flags gift_ping energy seen score badges boss_mask '
        'cleared_mask assist').split()


def fields(s):
    st = s.state()
    return {k:st[k] for k in KEYS}


def stable(s):
    s.until(lambda:not s.state()['save_request'] and not s.state()['render_busy'])
    time.sleep(.1)
    assert not s.state()['assist'] and not s.stats()['fault']


def save_page(s,disk,slot):
    stable(s)
    expected = fields(s)
    before = digests(disk)
    menu(s,1)
    row(s,slot)
    occupied = s.state()[f'save_slots_{slot}']
    s.press('a')
    if occupied:
        check(s,menu_screen=10,menu_row=slot)
        assert digests(disk)==before
        s.press('ret')
    done(s)
    after = digests(disk)
    assert [n for n in range(4) if before[n]!=after[n]]==[slot]
    s.press('a')
    stable(s)
    check(s,**expected)
    return dict(slot=slot+1,expected=expected,sha256=after,confirmed=bool(occupied))


def load_page(s,disk,item,cold=True):
    before = digests(disk)
    slot = item['slot']-1
    assert before[slot]==item['sha256'][slot]
    if cold:
        title_load(s)
    else:
        menu(s,2)
    row(s,slot)
    s.press('a')
    done(s)
    stable(s)
    state=s.state()
    after={k:state[k] for k in ('phase','pause_return','menu_screen','request_done','request_ready')}
    after['saved_with_enter']=item['confirmed']
    after['slot']=item['slot']
    print('LOAD EDGE',after,flush=True)
    with (s.folder/'loads.jsonl').open('a') as f:
        f.write(json.dumps(after)+'\n')
    assert state['phase'] in (13,item['expected']['phase']), after
    if state['phase']==13:
        check(s,pause_return=item['expected']['phase'])
        s.press('a')
    stable(s)
    check(s,**item['expected'])
    assert digests(disk)==before
    assert fresh_stats(s)['fault']==0


def checkpoint(s,disk,name,slot):
    stable(s)
    before = fields(s)
    pic(s,name+'-page',**before)
    assert before['phase'] in (25,27)
    signatures = digests(disk)
    snap(s)
    time.sleep(.14)
    s.press('b')
    check(s,phase=8 if before['phase']==25 else 23)
    snap(s,True)
    stable(s)
    check(s,**before)
    assert digests(disk)==signatures
    pic(s,name+'-restored',**before)
    result = save_page(s,disk,slot)
    result['name']=name
    return result


def t10(out,tmp):
    disk = tmp/'pages.ram'
    pages = [('locked',25,0), ('choose',25,1), ('accepted',25,2), ('ready',25,3),
             ('delivered',25,4), ('letter',27,4), ('reply',27,3)]
    saved = []
    for i in range(len(pages)+1):
        with Session(out/f'boot-{i+1}',disk) as s:
            if i==0:
                ready(s)
                s.tap_to_phase('ret',7)
                press(s,'a tab')
                check(s,friends_0=0)
            else:
                load_page(s,disk,saved[-1])
                pic(s,'cold-'+pages[i-1][0],**saved[-1]['expected'])
                saved[-1]['cold']=True
            if i==1:
                s.press('a')
                check(s,phase=8)
                press(s,'a a a a a a')
                check(s,phase=1,friends_0=1)
                press(s,'tab b a tab a right')
                check(s,bond_choice=1,request_on=0)
            elif i==2:
                s.press('a')
                check(s,request_alt=1,request_on=1,request_ready=0)
            elif i==3:
                s.press('a')
                check(s,phase=1,habitat=1,selection=0)
                s.observe()
                s.until(lambda:s.state()['phase']==1)
                check(s,request_ready=1,seen=8,record_count=1)
                press(s,'tab b a tab a')
            elif i==4:
                s.press('a')
                check(s,request_on=0,request_ready=0,request_done=1)
                assert s.state()['sound_event']&255==18
            elif i==5:
                press(s,'b b tab up down down ret')
                check(s,book_region=0,book_page=2)
            elif i==6:
                s.press('left')
                check(s,request_done=1,request_alt=1)
            elif i==7:
                press(s,'right a')
                check(s,phase=23,book_page=2,request_done=1,request_alt=1,request_on=0,request_ready=0)
                assert s.state()['sound_event']&255!=18
                break
            name,phase,page = pages[i]
            check(s,phase=phase,bond_page=page)
            saved.append(checkpoint(s,disk,name,i%4))
            (out/'checkpoints.json').write_text(json.dumps(saved,indent=2)+'\n')
    assert len(saved)==7 and all(item['cold'] for item in saved)
    (out/'checkpoints.json').write_text(json.dumps(saved,indent=2)+'\n')
    print('T10 PASS stock kernel; 7 pages, 7 snapshots, 7 saves and cold reopens, 3 confirmed replacements')
    return saved


def t09(out,tmp):
    disk=tmp/'two-stations.ram'
    data=route_data(tmp)
    # The two requests initially both use local slot 4. Their alternatives
    # both use slot 0, but their species and correspondence must stay distinct.
    with Session(out/'journey',disk) as s:
        ready(s)
        s.tap_to_phase('ret',7)
        for station in range(3):
            if station:
                s.travel(station)
            rowdata=data[station]
            goal,boss=rowdata[:2]
            slots=([boss] if boss!=9 else [])+[0,3,6,1,4,7]
            check(s,map_book=station,region=station,unlocked=station,assist=0)
            press(s,'a ret')
            check(s,phase=1)
            for slot in slots[:goal]:
                hour=rowdata[3+slot] if slot==boss else 0
                photograph(s,slot,hour,slot==boss,False,rowdata)
                print('T09 station',station,'slot',slot,'clear',s.state()['cleared_mask'],flush=True)
            check(s,cleared_mask=(2<<station)-1,assist=0)
            stable(s)
            s.tap_to_phase('tab',3)
            s.tap_to_phase('b',7)
            check(s,phase=7)
        check(s,boss_mask=4)
        press(s,'a '+'a '*8)
        check(s,phase=18)
        press(s,'a a tab a a')
        check(s,phase=25,bond_page=2,request_on=4,request_alt=0)
        press(s,'b b')
        s.travel(3)
        press(s,'a '+'a '*6)
        check(s,phase=1,friends_3=1)
        press(s,'tab b a tab a a b b')
        pic(s,'two-primary',phase=7,map_book=3,request_on=12,request_alt=0,request_ready=0,request_done=0)
        original=save_page(s,disk,0)
        s.travel(2)
        press(s,'a tab a right b b')
        check(s,phase=7,request_alt=4,request_on=12)
        s.travel(3)
        press(s,'a tab a right a')
        check(s,phase=1,habitat=0,selection=0,request_alt=12,request_on=12,request_ready=0)
        photograph(s,0,0,False,False,data[3])
        check(s,request_ready=8,request_on=12)
        stable(s)
        s.tap_to_phase('tab',3)
        s.tap_to_phase('b',7)
        s.tap_to_phase('a',8)
        s.tap_to_phase('tab',25)
        s.press('a')
        pic(s,'only-fujian',phase=25,bond_page=3,bond_choice=1,request_ready=8)
        press(s,'a b b')
        pic(s,'fujian-done',phase=7,request_on=4,request_done=8,request_alt=12,request_ready=0)
        later=save_page(s,disk,1)
        load_page(s,disk,original,cold=False)
        load_page(s,disk,later,cold=False)
    for n,item in enumerate([later,original]):
        with Session(out/f'cold-{n+1}',disk) as s:
            load_page(s,disk,item)
            press(s,'a tab a')
            pic(s,'fujian',phase=25,bond_page=4 if n==0 else 2,bond_choice=1-n)
            press(s,'b b')
            s.travel(2)
            press(s,'a tab a')
            pic(s,'jiangsu',phase=25,bond_page=2,bond_choice=1-n,request_ready=0)
            assert digests(disk)==later['sha256'] and not fresh_stats(s)['fault']
    print('T09 PASS stock kernel; ordinary progression, overlapping local slots, warm and reverse cold loads')
    return [original,later]


def t08(out,tmp):
    """Five cold boots. The first four append one diagnostic record each.
    The last reads all four forwards and backwards without writing a slot.
    """
    from run import command
    tree=ast.parse((ROOT/'scripts/build.py').read_text())
    src=next(ast.literal_eval(n.value) for n in ast.walk(tree)
             if isinstance(n,ast.Assign) and getattr(n.targets[0],'id','')=='src')
    main=(ROOT/'src/kernel/main.c').read_text()
    mark='game_state_view=(uint32_t)game.ewram;'
    assert main.count(mark)==1
    (tmp/'main.c').write_text(main.replace(mark,mark+' extern void request_probe(void);request_probe();'))
    src[src.index('src/kernel/main.c')]=tmp/'main.c'
    src[src.index('src/game/rules.c')]='scripts/qa/request_slots.c'
    elf=tmp/'request.elf'
    subprocess.run(['arm-none-eabi-gcc','-mcpu=arm926ej-s','-marm','-O2','-std=c99',
                    '-ffreestanding','-fno-builtin','-Wall','-Wextra','-Werror','-DGAME_RULES_KERNEL',
                    '-Isrc/gba','-Isrc/kernel','-Ibuild','-Isrc/game','-nostdlib',
                    '-Wl,-z,noexecstack','-Wl,-T,src/kernel/link.ld',*src,'-lgcc','-o',elf],
                   cwd=ROOT,check=True)
    disk=tmp/'fixture.ram'
    args=command(display='none',audio='none',mem_path=disk)
    args[args.index('-kernel')+1]=str(elf)
    previous=[hashlib.sha256(bytes(0x80000)).hexdigest()]*4
    records=[]
    for stage in range(5):
        serial=out/f'boot-{stage+1}.log'
        with (out/f'qemu-{stage+1}.log').open('w') as err:
            proc=subprocess.Popen(args+['-serial','file:'+str(serial)],cwd=ROOT,stdout=err,stderr=err)
            try:
                deadline=time.monotonic()+65
                while time.monotonic()<deadline:
                    if proc.poll() is not None:
                        raise RuntimeError('Diagnostic kernel exited early')
                    log=serial.read_text(errors='replace') if serial.exists() else ''
                    if any(line.startswith('T08 ') for line in log.splitlines()[:-1]) or (
                            'T08 ' in log and log.endswith('\n')):
                        break
                    time.sleep(.05)
                else:
                    raise TimeoutError(log[-600:])
            finally:
                proc.terminate()
                proc.wait(timeout=10)
        trace=[l for l in log.splitlines() if l.startswith(('T08 ','REQUEST'))]
        print(*trace,sep='\n',flush=True)
        assert 'SELFTEST failures=0\n' in log and trace[0]==f'REQUEST FIXTURE stage={stage}'
        assert trace[-1].startswith('T08 checks=') and trace[-1].endswith(' errors=0')
        current=digests(disk)
        assert [i for i in range(4) if current[i]!=previous[i]]==([stage] if stage<4 else [])
        previous=current
        records.append(dict(boot=stage+1,sha256=current,trace=trace))
    print('T08 PASS diagnostic kernel, same state, all 12 second targets and hides, shuffled delivery, 5 boots')
    return dict(boot_log=records,diagnostic_sha256=hashlib.sha256(elf.read_bytes()).hexdigest())

def main():
    if not __debug__:
        raise RuntimeError('Run without -O to enable assertions.')
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output',type=Path)
    parser.add_argument('--case',choices=('T08','T09','T10'))
    args=parser.parse_args()
    out=args.output.resolve()
    out.mkdir(parents=True,exist_ok=False)
    names=['build/kernel.elf','build/feather.gba','scripts/qa/request_slots.py']
    if (ROOT/'scripts/qa/request_slots.c').exists():
        names.append('scripts/qa/request_slots.c')
    def fingerprints():
        return {f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in names}
    initial=fingerprints()
    (out/'sources.json').write_text(json.dumps(initial,indent=2)+'\n')
    for name in ([args.case] if args.case else ['T08','T09','T10']):
        dest=out/name
        dest.mkdir()
        with tempfile.TemporaryDirectory(prefix='request-slots-') as folder:
            result=globals()[name.lower()](dest,Path(folder))
        assert initial==fingerprints()
        summary=dict(case=name,status='PASS',diagnostic=name=='T08',observations=result)
        (dest/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')


if __name__=='__main__':
    main()
