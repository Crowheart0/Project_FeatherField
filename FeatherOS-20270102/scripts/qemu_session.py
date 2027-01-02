"""QMP harness controlling only the actual bare-metal ARM machine."""
import errno, json, re, shutil, socket, struct, subprocess, tempfile, time
from pathlib import Path
from run import ROOT, command, acquire_ram_lock, release_ram_lock
class Session:
    def __init__(self,folder,ram_path=None,extra=None):
        self.folder=Path(folder).resolve();self.folder.mkdir(parents=True,exist_ok=True)
        self.temp=tempfile.TemporaryDirectory(prefix='feather-qmp-')
        self.sockpath=Path(self.temp.name)/'qmp.sock'
        self.runtime=Path(self.temp.name)
        # Native Linux files avoid per-byte UART writes blocking on WSL DrvFS.
        self.logpath=self.runtime/'serial.log';self.wav=self.runtime/'audio.wav'
        self.ram=self.runtime/'ram.bin' if ram_path is None else Path(ram_path)
        self.lock_fd=None
        self.events=[]
        try:
            self.lock_fd=acquire_ram_lock(self.ram)
            self.err=(self.runtime/'qemu.log').open('w')
            args=command(display='none',wav=str(self.wav),mem_path=str(self.ram),extra=extra)+['-serial',f'file:{self.logpath}',
                   '-qmp',f'unix:{self.sockpath},server=on,wait=off']
            self.started=time.monotonic();self.proc=subprocess.Popen(args,cwd=ROOT,stdout=self.err,stderr=self.err,
                pass_fds=(int(self.lock_fd),self.lock_fd.sidecar))
            self.sock=socket.socket(socket.AF_UNIX);self.sock.settimeout(10)
            deadline=time.monotonic()+22
            while True:
                try:self.sock.connect(str(self.sockpath));break
                except (FileNotFoundError,ConnectionRefusedError):
                    if self.proc.poll() is not None:
                        self.err.flush()
                        text=(self.runtime/'qemu.log').read_text(errors='replace')
                        raise RuntimeError('QEMU failed to start: '+text[-1200:].strip())
                    if time.monotonic()>deadline:raise TimeoutError('QMP did not start')
                    time.sleep(.05)
            self.stream=self.sock.makefile('rwb',buffering=0);self._read();self.qmp('qmp_capabilities')
        except BaseException:
            self._dispose()
            raise

    def _dispose(self):
        try:
            if getattr(self,'proc',None) and self.proc.poll() is None:
                self.proc.terminate()
                try:self.proc.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    self.proc.kill()
                    self.proc.wait(timeout=5)
        finally:
            for handle in ('stream','sock','err'):
                obj=getattr(self,handle,None)
                if obj is not None:obj.close()
            try:release_ram_lock(self.lock_fd)
            finally:
                self.lock_fd=None
                self.temp.cleanup()

    def _read(self):
        while True:
            line=self.stream.readline()
            if not line:raise EOFError('QMP closed')
            obj=json.loads(line)
            if 'event' not in obj:return obj
    def qmp(self,cmd,**args):
        payload={'execute':cmd}
        if args:payload['arguments']=args
        self.stream.write((json.dumps(payload)+'\n').encode());response=self._read()
        if 'error' in response:raise RuntimeError(response['error'])
        return response.get('return',response)
    def key(self,key,hold=250):
        self.events.append({'t':round(time.monotonic()-self.started,3),'key':key,'hold_ms':hold})
        return self.qmp('send-key',keys=[{'type':'qcode','data':key}],**{'hold-time':hold})
    def screenshot(self,name='screen.ppm'):
        path=self.runtime/name;self.qmp('screendump',filename=str(path))
        dest=self.folder/name;shutil.copy2(path,dest);return dest
    def audio_time(self):
        return max(0,self.wav.stat().st_size-44)/(44100*4)
    def log(self):
        try:return self.logpath.read_text(errors='replace')
        except FileNotFoundError:return ''
        except OSError as e:
            # WSL DrvFS can transiently return ENODATA while QEMU appends a file.
            if e.errno==errno.ENODATA:return ''
            raise
    def stats(self):
        lines=[s for s in self.log().splitlines() if s.startswith('STAT ')]
        for line in reversed(lines):
            try:
                values={k:int(v) for k,v in (x.split('=') for x in line.split()[1:])}
                if 'seen' in values:return values
            except ValueError:pass  # UART may be in the middle of writing a line.
        return {}
    def state(self):
        """Read actual ARM guest RAM via QMP; never write or bypass input/game logic."""
        path=self.runtime/'state.bin'
        if not hasattr(self,'state_address'):
            symbols=subprocess.check_output(['arm-none-eabi-nm',str(ROOT/'build/kernel.elf')],text=True)
            match=re.search(r'^([0-9a-fA-F]+) [A-Za-z] game_state_view$',symbols,re.M)
            if not match:raise RuntimeError('Missing game_state_view diagnostic symbol')
            self.qmp('pmemsave',val=int(match[1],16),size=4,filename=str(path))
            self.state_address=struct.unpack('<I',path.read_bytes())[0]
            if not self.state_address:raise RuntimeError('Game is not ready')
        names=['magic','phase','habitat','selection','energy','day','time','score','seen','observations',
               'message','redraws','input_count','location','alert','focus_ticks','focus_pos','focus_dir','focus_misses',
               'focus_stage','follow_left','stamps','random_state','airborne','flight_ticks',
               'bird_x','bird_y','camera_x','camera_y','flight_dx','flight_dy',
               'region','unlocked','map_x','map_y','facing','atlas_seen','atlas_page',
               *(f'region_seen_{i}' for i in range(13)),
               'cleared_mask','journal_return','trip_region','map_book','route_cursor','badge_page','badges',
               'boss_mask','cheat_step','assist','tide_pass','time_chain','flight_guard','clean_count','flight_count','earned_badges',
               'badge_banner_ticks','badge_banner_id','sad_ticks','flock_ticks',
               'world_ticks','flush_ticks','wild_slot','encounter','notice','start_habitat',
               'wardrobe_row','gender','hair','hat','shirt','pants','guide_step','reply','branch',
               'tutorial_page','guide_seen','tutorial_seen','idle_ticks','sound_event','audio_off',
               'reward_flags','filter','pin','bonus_track',
               'pause_return','menu_row','menu_screen','save_request','save_result',
               *(f'save_slots_{i}' for i in range(4)),'crew','game_ticks','cheat_ticks',
               'scope','sea_day','sea_clock','sea_count','sea_best','sea_spawn','sea_mark_ticks','sea_mark_id',
               'sea_gift','sea_route','sea_event','sea_event_clock',
               *[f'flock_{i}_{f}' for i in range(6) for f in ('x','y','size','speed','species','state')],
               'sea_pan','about_gift','badge_ping','gift_ping','finale_ticks','reward_return','finale_played',
               'render_busy','render_seq','host_clock',
               'sound_queue_0','sound_queue_1','sound_queue_2','sound_queue_3','atlas_high','restart_return','productive_legs','energy_earned',
               'squad','deck_target','deck_hold','deck_stamps','deck_last','deck_hint','deck_bonus','crew_cursor','squad_draft','album_cursor','book_page','favorite','first_photo','best_photo','outer_runs','season','weather','trail_mode','trail_solved','trail_marks','trip_marks','reminder','reminder_map','seabird_goal','goal_passed','photo_flags','best_rating','wish','book_region','challenge_slot','challenge_done','encounter_ticks','trip_hits','record_count',
               *[f'{col}_{i}' for col in ('behavior','photo','origin') for i in range(39)],
               *[f'{col}_{i}' for col in ('friends','visits') for i in range(12)],*[f'seasonal_{i}' for i in range(4)],'deck_origin','event_points','quit_after_save','deck_follow','plan_gold',
               'walk_held','walk_repeat','photo_mode','photo_detail','catalogue','last_id','improved','active_pan',
               'tracking','track_slot','track_ticks','track_steps','track_pan',
               *[f'{kind}_{k}' for kind in ('last','first','pinned') for k in ('meta','points','scene')],
               *[f'first_context_{i}' for i in range(39)],
               *[f'print_{i}_{pose}_{k}' for i in range(39) for pose in range(4) for k in ('meta','points','scene')],
               'request_on','request_alt','request_ready','request_done','hide_found','hide_pass','hide_new','bond_page','bond_choice']
        self.qmp('pmemsave',val=self.state_address,size=len(names)*4,filename=str(path))
        return dict(zip(names,struct.unpack('<'+str(len(names))+'I',path.read_bytes())))
    @staticmethod
    def focus_target(state):
        bird=state['habitat']*3+state['selection'];base=bird%3+1
        offset=bird*7+state['day']*3
        if base==1:lo,width=18+offset%19,18
        elif not state['focus_stage']:lo,width=12+offset%8,(12 if base==2 else 8)
        else:lo,width=40+offset%9,(8 if base==2 else 6)
        # Outside Nanhui read the rendered meter in lock_focus instead.
        return lo,lo+width

    def displayed_target(self,state):
        from PIL import Image
        expected,_=self.focus_target(state)
        file=self.runtime/'meter.ppm'
        self.qmp('screendump',filename=str(file))
        with Image.open(file) as screen:
            cells=[]
            for cell in range(61):
                r,g,b=screen.getpixel((20+(30+3*cell)*5//2,36+131*5//2))
                if (g>r+35 and g>b+35) or (r>g+40 and g>b+45):
                    cells.append(cell)
        if cells and cells[0]==expected and cells==list(range(expected,cells[-1]+1)):
            return expected,cells[-1]+1
        # The sea habitat breaks the 1/2/3 cost-per-slot convention, so the
        # formula above only double-checks; the rendered window is the truth.
        if cells and cells==list(range(cells[0],cells[-1]+1)):
            return cells[0],cells[-1]+1
        return None

    def tap_to_phase(self,key,target,hold=140):
        """Allow a screen to finish drawing before sending the next key edge."""
        deadline=time.monotonic()+8
        while time.monotonic()<deadline:
            if self.state()['phase']==target:
                return
            self.set_keys({key},True)
            time.sleep(hold/1000)
            self.set_keys({key},False)
            time.sleep(.15)
        raise AssertionError(('phase transition',key,target,self.state()))

    def press(self,key):
        before=self.state()['input_count']
        for _ in range(5):
            self.set_keys({key},True)
            time.sleep(.12)
            self.set_keys({key},False)
            time.sleep(.12)
            if self.state()['input_count']!=before:return
        raise AssertionError(('key not read',key,self.state()))

    def travel(self,destination):
        self.tap_to_phase('x',10)
        for _ in range(12):
            if self.state()['route_cursor']==destination:break
            self.press('right')
        self.tap_to_phase('z',7)
        assert self.state()['map_book']==destination

    def walk(self,key,count=1):
        axis='map_x' if key in ('left','right') else 'map_y'
        for _ in range(count):
            start=self.state()[axis]
            for attempt in range(4):
                self.key(key,110)
                time.sleep(.22)
                if self.state()[axis]!=start: break
            else: raise AssertionError(('map step',key,self.state()))

    def start_field(self):
        if self.state()['phase']==0:
            self.tap_to_phase('ret',7)
            self.tap_to_phase('z',8)
            self.tap_to_phase('ret',1)
        else:
            self.key('ret',150)
        self.until(lambda:self.state()['phase']==1)
        time.sleep(.2)

    def center_bird(self):
        """Pan the glasses until the perched bird sits in the centre. Each
        press waits for the guest to consume it, so the camera never lags
        the reads and never overshoots."""
        def signed(v):
            return v-2**32 if v>=2**31 else v
        for _ in range(24):
            st=self.state()
            dx=signed(st['bird_x'])-signed(st['camera_x'])
            dy=signed(st['bird_y'])-signed(st['camera_y'])
            if abs(dx)<=12 and abs(dy)<=8:  # clearly inside either circular lens
                return
            if abs(dx)>12:
                self.press('right' if dx>0 else 'left')
            else:
                self.press('down' if dy>0 else 'up')
            time.sleep(.05)

    def start_watch(self, hold=120, wanted=None):
        """Select a branch for branch-specific tests using only ordinary free cancellations."""
        for attempt in range(32):
            self.until(lambda:not self.state()["flock_ticks"])
            self.key('z',hold)
            self.until(lambda:self.state()['phase'] in (4,6,16))
            if self.state()['phase']==16:  # PAN: find the bird, then press again
                for _ in range(4):
                    self.center_bird()
                    self.key('z',hold)
                    try:
                        self.until(lambda:self.state()['phase'] in (4,6), timeout=8)
                        break
                    except Exception:
                        if self.state()['phase'] in (4,6):
                            break  # the slow guest finally opened the watch
                        if self.state()['phase']!=16:
                            raise
                        time.sleep(.3)
                else:
                    self.until(lambda:self.state()['phase'] in (4,6))
            phase=self.state()['phase']
            if wanted is None or phase==wanted:
                return phase
            # QEMU send-key holds the entry key asynchronously. Wait out a long
            # key-hold test before sending one cancellation to this attempt.
            time.sleep(hold/1000+.15)
            self.set_keys({'x'},True)
            time.sleep(.14)
            self.set_keys({'x'},False)
            self.until(lambda:self.state()['phase']==1)
            time.sleep(.18)
        raise AssertionError('Expected random encounter did not appear after 32 attempts')

    @staticmethod
    def framing_key(state):
        dx=state['bird_x']-state['camera_x']
        dy=state['bird_y']-state['camera_y']
        if abs(dx)<=6 and abs(dy)<=5:
            return 'z'
        if abs(dx)>abs(dy):
            return 'right' if dx>0 else 'left'
        return 'down' if dy>0 else 'up'

    def set_keys(self,keys,down):
        if not keys:return
        events=[{'type':'key','data':{'down':down,'key':{'type':'qcode','data':k}}} for k in sorted(keys)]
        self.events.append({'t':round(time.monotonic()-self.started,3),'keys':sorted(keys),'down':down})
        self.qmp('input-send-event',events=events)

    def frame_bird(self):
        deadline=time.monotonic()+25
        held=set()
        try:
            while time.monotonic()<deadline:
                state=self.state()
                if state['phase']==4:return
                if state['phase']!=6:raise AssertionError(('Framing failed',state))
                dx=state['bird_x']-state['camera_x']
                dy=state['bird_y']-state['camera_y']
                wanted=set()
                if abs(dx)>6:wanted.add('right' if dx>0 else 'left')
                if abs(dy)>4:wanted.add('down' if dy>0 else 'up')
                self.set_keys(held-wanted,False)
                self.set_keys(wanted-held,True)
                held=wanted
                if not held:
                    self.set_keys({'z'},True)
                    time.sleep(.09)
                    self.set_keys({'z'},False)
                    time.sleep(.12)
                else:time.sleep(.035)
        finally:
            self.set_keys(held,False)
        raise TimeoutError(('Failed to center the moving bird',self.state()))
    def lock_focus(self, gold=False):
        """Watch the meter and press a real key inside its target, like a player."""
        deadline=time.monotonic()+22
        targets={}
        while time.monotonic()<deadline:
            state=self.state()
            if state['phase']==5:
                self.until(lambda:self.state()['phase']!=5)
                return self.state()
            if state['phase']!=4:return state
            stage=state['focus_stage']
            if (state['region'] or stage==2) and stage not in targets:
                target=self.displayed_target(state)
                if not target:time.sleep(.04);continue
                targets[stage]=target
            lo,hi=targets.get(stage,self.focus_target(state))
            if gold:
                lo=lo+(hi-lo-2)//2
                hi=lo+2
            else:
                margin=min(2,(hi-lo-1)//2)
                lo+=margin
                hi-=margin
            if lo<=state['focus_pos']<hi:
                self.key('z',80);time.sleep(.18)
            else:time.sleep(.01)
        raise TimeoutError('Focus meter did not reach its target')
    def observe(self, gold=False, flying=False):
        before=self.state();bird=before['habitat']*3+before['selection']
        if self.start_watch(180,wanted=6 if flying else None)==6:
            time.sleep(.28)
            self.frame_bird()
        time.sleep(.25) # Release the entry press before the lock press.
        after=self.lock_focus(gold=gold)
        if not after['seen']&(1<<bird):raise AssertionError(('Observation failed',before,after))
        return after
    def until(self,predicate,timeout=20):
        deadline=time.monotonic()+timeout
        while time.monotonic()<deadline:
            if self.proc.poll() is not None:raise RuntimeError('QEMU exited unexpectedly')
            if predicate():return
            time.sleep(.05)
        raise TimeoutError('Condition timed out; latest log:\n'+self.log()[-1500:])
    def close(self):
        try:
            if self.proc.poll() is None:
                try:self.qmp('quit')
                except (EOFError,OSError):pass
            code=self.proc.wait(timeout=10)
            self.err.flush()
            (self.folder/'events.json').write_text(json.dumps(self.events,indent=2))
            for name in ['serial.log','audio.wav','qemu.log']:
                shutil.copy2(self.runtime/name,self.folder/name)
            if code:raise RuntimeError(f'QEMU exited with status {code}')
        finally:
            self._dispose()

    def __enter__(self):return self
    def __exit__(self,*args):self.close()
