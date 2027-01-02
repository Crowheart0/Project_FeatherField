#!/usr/bin/python3
"""A new RAM disk, three cold boots, normal keys only. Retain QMP and PL110 evidence."""
import sys, time, tempfile, subprocess, json
from pathlib import Path
root = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(root/'scripts'))
from qemu_session import Session
from device_audit import ready, capture, fresh_stats
from fieldbook_cases import menu, done
from upgrade_cases import title_load

def check(s, **expected):
    state=s.state()
    actual={k:state[k] for k in expected}
    assert actual==expected, (expected,actual)
    return state

def pic(s, name, **expected):
    s.until(lambda: not s.state()['render_busy'])
    time.sleep(.34)
    st=check(s, **expected)
    frame=capture(s, name)
    assert len(set(frame.getdata()))>=8, name
    keys='phase map_x map_y habitat selection friends_0 energy seen request_on request_alt request_ready request_done hide_found hide_pass hide_new bond_page bond_choice book_page'.split()
    record={k:st[k] for k in keys}
    (s.folder/(name+'.json')).write_text(json.dumps(record,indent=2))
    print(name, *(record[k] for k in keys), flush=True)

def press(s, names):
    for k in names.split():s.press(k)

def save(s, row):
    menu(s,1)
    for _ in range(row):s.press('down')
    check(s,menu_row=row)
    s.press('a')
    done(s)
    s.tap_to_phase('a',7)
    assert fresh_stats(s)['fault']==0

def play(out, disk):
    with Session(out/'play',disk) as s:
        ready(s)
        pic(s,'01-title',phase=0)
        s.tap_to_phase('ret',7)
        pic(s,'02-map',phase=7,map_book=0)
        press(s,'a tab')
        pic(s,'03-locked',phase=25,bond_page=0,friends_0=0)
        s.press('a')
        pic(s,'04-guide',phase=8,request_on=0)
        press(s,'a a a a a a')
        check(s,phase=1,friends_0=1)
        press(s,'tab b')
        start=check(s,phase=7)
        moves=dict(R='right',L='left',U='up',D='down')
        path='RRRUURU'
        for i,k in enumerate(path):
            s.walk(moves[k])
            if i==5:pic(s,'05-trail',phase=7,map_x=6,map_y=2)
        pic(s,'06-discovery',phase=7,map_x=6,map_y=1)
        s.press('a')
        pic(s,'07-stamp',phase=26,hide_found=1,hide_pass=1,hide_new=1)
        press(s,'b a')
        check(s,phase=26,hide_new=0,hide_pass=1)
        s.press('b')
        for k in path[::-1]:s.walk(moves[k.translate(str.maketrans('RLUD','LRDU'))])
        check(s,phase=7,map_x=start['map_x'],map_y=start['map_y'])
        press(s,'a tab')
        pic(s,'08-story',phase=25,bond_page=0)
        press(s,'a right')
        pic(s,'09-choice',phase=25,bond_page=1,bond_choice=1)
        s.press('a')
        pic(s,'10-clue',phase=25,bond_page=2,request_on=1,request_alt=1)
        s.press('left')
        check(s,request_alt=0)
        press(s,'right a')
        pic(s,'11-survey',phase=1,habitat=1,selection=0,energy=9,request_ready=0)
        s.start_watch(wanted=4)
        time.sleep(.25)
        s.lock_focus()
        s.until(lambda:s.state()['phase']==1)
        pic(s,'12-photo',phase=1,request_ready=1,seen=8,hide_pass=0,energy=8)
        press(s,'tab b')
        save(s,0)
    with Session(out/'return',disk) as s:
        title_load(s)
        s.press('a')
        done(s)
        s.tap_to_phase('a',7)
        pic(s,'13-home',phase=7,request_on=1,request_alt=1,request_ready=1,request_done=0,hide_found=1,hide_pass=0)
        press(s,'a tab a')
        pic(s,'14-thanks',phase=25,bond_page=3)
        s.press('a')
        pic(s,'15-token',phase=25,bond_page=4,request_on=0,request_done=1,request_ready=0)
        press(s,'b b')
        save(s,1)
    with Session(out/'album',disk) as s:
        title_load(s)
        press(s,'down a')
        done(s)
        s.tap_to_phase('a',7)
        check(s,request_alt=1,request_done=1,hide_found=1,hide_pass=0,request_ready=0)
        press(s,'tab up down down')
        pic(s,'16-collection',phase=23,book_page=2,book_region=0)
        s.press('ret')
        pic(s,'17-letter',phase=27)
        press(s,'b tab')
        pic(s,'18-lookout',phase=28)
        press(s,'a b b')
        check(s,phase=7,request_done=1,hide_pass=0)
        assert fresh_stats(s)['fault']==0
        print('PASS three boots / two slots / PL050 & PL110 / zero faults')

if __name__=='__main__':
    out=Path(sys.argv[1]).resolve()
    out.mkdir(parents=True,exist_ok=False)
    print(subprocess.check_output(['qemu-system-arm','--version'],text=True).splitlines()[0])
    with tempfile.TemporaryDirectory(prefix='field-stories-') as tmp:
        play(out,Path(tmp)/'play.ram')

