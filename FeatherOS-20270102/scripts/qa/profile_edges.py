#!/usr/bin/python3
"""Observer-only QMP reads and key presses. Optional disk must be an audit sample. Never opens original in a VM."""
from pathlib import Path
import sys, json, time, hashlib, tempfile, traceback, subprocess,shutil
sys.path.insert(0,str(Path.cwd()/'scripts'))
from qemu_session import Session
from device_audit import capture,ready,fresh_stats
from fieldbook_cases import menu,done
from upgrade_cases import title_load
from qa.camera import album,turn
from qa.device import book
from qa.journey import photograph,route_data
def press(s,keys):
 for k in keys.split():s.press(k)
def get(s,tag):
 s.until(lambda:not s.state()['render_busy'])
 time.sleep(.30)
 st=s.state()
 if not tag.startswith('chord-'):capture(s,tag)
 r={k:st[k] for k in 'phase region seen time score energy trip_region challenge_slot trip_hits sound_event audio_off message request_on request_ready favorite last_id photo_detail photo_mode album_cursor pinned_meta pinned_points pinned_scene last_points print_38_3_points'.split()}
 r['fx']=st['sound_event']&255
 r['stat']=s.stats()
 assert r['stat'].get('fault')==0
 results[tag]=r
 print(tag,*(r[k] for k in 'phase region trip_region challenge_slot fx audio_off message request_ready favorite photo_detail photo_mode pinned_points'.split()),flush=True)
 return r
def audio(s,ram):
 ready(s);s.start_field()
 s.until(lambda:not s.state()['flock_ticks'])
 s.tap_to_phase('a',16);get(s,'pan')
 s.center_bird();s.press('a')
 s.until(lambda:s.state()['phase'] in (4,6))
 get(s,'watch')
 s.tap_to_phase('b',1)
 s.key('p',80);time.sleep(.25);s.key('m',80)
 s.until(lambda:s.state()['audio_off']==3)
 fresh_stats(s)
 get(s,'mute')
 press(s,'esc up a')
 s.tap_to_phase('ret',0)
 fresh_stats(s)
 a=get(s,'title')
 assert a['audio_off']==3 and not a['stat']['playing']
 assert results['pan']['fx']==16
def plan(s,ram):
 ready(s);s.start_field()
 row=route_data(ram.parent)[0]
 for i in (0,3,6):photograph(s,i,0,False,False,row)
 assert s.state()['unlocked']>=1
 press(s,'b tab up down down down a')
 assert get(s,'new-plan')['challenge_slot']
 press(s,'b b')
 s.travel(1)
 press(s,'tab up down down down')
 get(s,'other-map')
 s.press('a')
 get(s,'other-cancel')
 press(s,'b b')
 s.travel(0)
 press(s,'a ret tab up down down down')
 a=get(s,'home-plan')
 assert a['challenge_slot']==results['new-plan']['challenge_slot']==results['other-cancel']['challenge_slot']
def cue(s,ram):
 ready(s);s.tap_to_phase('ret',7)
 press(s,'a a a a a a a')
 assert s.state()['friends_0']==1
 press(s,'tab b a tab a right a a')
 s.observe()
 assert s.state()['request_ready']==1
 book(s);s.tap_to_phase('tab',1)
 assert s.state()['reminder']==1
 s.until(lambda:not s.state()['badge_banner_ticks'] and not s.state()['flock_ticks'])
 press(s,'down up')
 get(s,'booked-masked')
 press(s,'up')
 get(s,'time-label')
 s.press('a')
 get(s,'time-rejection')
if __name__=='__main__':
 out=Path(sys.argv[1]).resolve();out.mkdir(parents=True,exist_ok=False)
 results={}
 for test in (audio,plan,cue):
  with tempfile.TemporaryDirectory() as d:
   disk=Path(d)/'test.ram'
   with Session(out/test.__name__,disk) as s:test(s,disk)
  (out/'checks.json').write_text(json.dumps(results,indent=2))
 print('PASS muted return to title, peek cue, plan ownership and simultaneous reminders')
