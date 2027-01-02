#!/usr/bin/env python3
"""R08. Run after scripts/build.py: python3 -B scripts/qa/fx_probe.py NEW_FOLDER [--case FX-01].

A separate instrumented ARM kernel runs an ARM7 diagnostic cartridge. The latter
calls the actual game sound() and writes its four-word queue. The normal drain,
mixer and PL041 driver run on VersatilePB. No game input, disk or speaker claim.
Only a WAV device is used, with background music off throughout.
"""
import argparse
import array
import ast
import hashlib
import json
import math
from pathlib import Path
import re
import struct
import subprocess
import sys
import tempfile
import time
import wave

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT/'scripts'))
from run import command
from field_sounds import cues, write_bank

NAMES = ['NONE', *cues]
# (case, cartridge batches before pumping, expected voice starts in order)
GROUPS = [('FX-01', [[i]], [i]) for i in range(1, 19)] + [
    ('FX-02', [[1, 8, 18, 11]], [18, 11, 1, 8]),       # one frame, both priorities
    ('FX-03', [[3, 2, 7, 15, 18]], [3, 2, 7, 15]),     # 5th cannot enter four slots
    ('FX-04', [[1, 2, 3, 4], [5, 6, 7, 8], [18, 11, 9]],
     [18, 11, 3, 4, 5, 6, 7, 8]),                       # evict 1,2; refuse 9
]
GUEST = r'''
#include "rules.c"
volatile GameState game_state __attribute__((section(".game_state"),aligned(4)));
static const uint8_t batches[][6]={BATCHES};
void game_main(void) {
    volatile GameState *g=&game_state;
    rules_init(g);
    for(unsigned n=0;n<sizeof batches/sizeof batches[0];n++) {
        for(unsigned k=0;batches[n][k];k++)sound(g,batches[n][k]);
        g->render_seq=n+1;
        while(g->sound_queue[0]) {}
    }
    for(;;) {}
}
'''
# The diagnostic scheduler spaces independent events with silence. For the
# mixer overflow test it drains 4+4+3 without letting a voice consume a slot.
SCHEDULER = r'''
static const unsigned char pump_after[]={PUMP_AFTER};
volatile unsigned fx_rows[64][10];
static void fx_wait(unsigned n) {
    unsigned start=audio_count();
    while(audio_count()-start<n)audio_pump();
}
static void run_probe(void) {
    audio_toggle();
    if(audio_playing()){uart_puts("PROBE MUSIC ERROR\n");for(;;){}}
    fx_wait(11025);
    for(unsigned n=0;n<sizeof pump_after;n++) {
        const unsigned addr=0x02000000u;
        for(unsigned k=0;k<1024 && !game.fault;k++){
            gba_run_until_ewram_change(&game,2048,offsetof(GameState,render_seq));
            if(gba_read(&game,addr+offsetof(GameState,render_seq),4)==n+1)break;
        }
        if(game.fault || gba_read(&game,addr+offsetof(GameState,render_seq),4)!=n+1){
            uart_puts("PROBE CARTRIDGE ERROR\n"); for(;;){}
        }
        volatile unsigned *r=fx_rows[n];
        r[0]=audio_count();
        r[1]=gba_read(&game,addr+offsetof(GameState,sound_event),4);
        for(unsigned i=0;i<4;i++)r[i+2]=gba_read(&game,addr+offsetof(GameState,sound_queue)+4*i,4);
        drain_sound_queue();
        for(unsigned i=0;i<4;i++)if(gba_read(&game,addr+offsetof(GameState,sound_queue)+4*i,4)){
            uart_puts("PROBE DRAIN ERROR\n");for(;;){}
        }
        if(pump_after[n]){
            unsigned started=audio_count();
            while(audio_fx_finished()+audio_fx_dropped()<audio_fx_count()){
                audio_pump();
                if(audio_count()-started>22050u*5){uart_puts("PROBE TIME ERROR\n"); for(;;){}}
            }
            fx_wait(4096);
        }
        r[6]=audio_fx_count();r[7]=audio_fx_dropped();
        r[8]=audio_fx_started();r[9]=audio_fx_finished();
    }
    fx_wait(11025);
    status();uart_puts("PROBE COMPLETE\n");
    for(;;)audio_pump();
}
'''
TRACE = r'''
volatile uint16_t fx_frames[524288];
volatile unsigned fx_voices[64][3];
'''
VOICE = r'''
if(fx_starts<64){
    fx_voices[fx_starts][0]=samples;
    fx_voices[fx_starts][1]=fx_pos[v];
    fx_voices[fx_starts][2]=v;
}
'''


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def insert(text, hook, before):
    if text.count(hook) != 1:
        raise RuntimeError('Probe needs review, source marker changed: '+hook)
    return text.replace(hook, before+hook)


def build(temp, groups):
    write_bank(temp)
    for name in ('effects.pcm','effects_bank.h'):
        assert digest(temp/name)==digest(ROOT/'build'/name), ('Effects bank differs from original',name)
    def compile_at(cwd, *args):
        subprocess.run(args, cwd=cwd, check=True)
    batches = ['{'+','.join(str(i) for i in batch)+'}' for _, block, _ in groups for batch in block]
    pumps = [str(int(j+1 == len(block))) for _, block, _ in groups for j in range(len(block))]
    (temp/'cart.c').write_text(GUEST.replace('BATCHES', ','.join(batches)))
    compile_at(ROOT, 'arm-none-eabi-gcc', '-mcpu=arm7tdmi', '-marm', '-O2', '-std=c99',
               '-ffreestanding', '-fno-builtin', '-fno-unwind-tables', '-nostdlib', '-Isrc/game',
               '-Wl,--build-id=none', '-Wl,-z,noexecstack', '-Tsrc/game/link.ld',
               'src/game/start.S', temp/'cart.c', '-o', temp/'cart.elf')
    (temp/'build').mkdir()
    compile_at(temp, 'arm-none-eabi-objcopy', '-O', 'binary', 'cart.elf', 'build/feather.gba')
    # Match the production object's symbol names without replacing its files.
    compile_at(temp, 'arm-none-eabi-objcopy', '-I', 'binary', '-O', 'elf32-littlearm',
               '-B', 'arm', 'build/feather.gba', 'cart.o')
    main = (ROOT/'src/kernel/main.c').read_text()
    main = insert(main, 'void kernel_main(void)', SCHEDULER.replace('PUMP_AFTER', ','.join(pumps)))
    main = insert(main, 'unsigned last=clock_us(),last_hud=last,', 'run_probe();\n    ')
    drivers = (ROOT/'src/kernel/drivers.c').read_text()
    drivers = insert(drivers, 'void audio_pump(void)', TRACE)
    drivers = insert(drivers, 'fx_pending[v]=0;fx_starts++;', VOICE)
    drivers = insert(drivers, 'MMIO(AUDIO+0x90)=value;MMIO(AUDIO+0x90)=value;',
                     'if(samples<524288)fx_frames[samples]=value;\n        ')
    (temp/'main.c').write_text(main)
    (temp/'drivers.c').write_text(drivers)
    tree = ast.parse((ROOT/'scripts/build.py').read_text())
    src = next(ast.literal_eval(n.value) for n in ast.walk(tree)
               if isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', '') == 'src')
    for old, new in [('build/rom.o','cart.o'), ('src/kernel/main.c','main.c'),
                     ('src/kernel/drivers.c','drivers.c')]:
        src[src.index(old)] = temp/new
    elf = temp/'probe.elf'
    compile_at(ROOT, 'arm-none-eabi-gcc', '-mcpu=arm926ej-s', '-marm', '-O2', '-std=c99',
               '-ffreestanding', '-fno-builtin', '-Wall', '-Wextra', '-Werror', '-DGAME_RULES_KERNEL',
               '-Isrc/gba', '-Isrc/kernel', '-Ibuild', '-nostdlib', '-Wl,-z,noexecstack',
               '-Wl,-T,src/kernel/link.ld', *src, '-lgcc', '-o', elf)
    return elf


def capture(temp, out, elf):
    ram = temp/'fresh.ram'
    args = command(display='none', wav=out/'pl041.wav', mem_path=ram)
    args[args.index('-kernel')+1] = str(elf)
    serial = out/'serial.log'
    with (out/'qemu.log').open('w') as err:
        proc = subprocess.Popen(args+['-serial', 'file:'+str(serial)], cwd=ROOT,
                                stdout=err, stderr=err)
        try:
            until = time.monotonic()+90
            while time.monotonic() < until:
                if proc.poll() is not None:
                    raise RuntimeError('QEMU exited before probe completion')
                log = serial.read_text(errors='replace') if serial.exists() else ''
                if 'PROBE ' in log:
                    break
                time.sleep(.08)
            else:
                raise TimeoutError('probe did not finish in 90 seconds')
        finally:
            proc.terminate()
            proc.wait(timeout=10)
    assert 'PROBE COMPLETE' in log and 'SELFTEST failures=0' in log, log[-500:]
    stat = next(s for s in log.splitlines() if s.startswith('STAT '))
    stat = {k:int(v) for k,v in (kv.split('=') for kv in stat.split()[1:])}
    assert stat['fault'] == stat['playing'] == 0 and stat['ins'] > 0 and stat['audio'] < 524288, stat
    addresses = {c[3]:int(c[0],16) for l in subprocess.check_output(
        ['arm-none-eabi-nm', '-Sn', elf], text=True).splitlines() if len(c:=l.split())==4}
    with ram.open('rb') as f:
        def read(name,n):
            f.seek(addresses[name])
            result=f.read(n)
            assert len(result)==n
            return result
        starts = list(struct.iter_unpack('<3I', read('fx_voices', stat['fxstart']*12)))
        rows = list(struct.iter_unpack('<10I', read('fx_rows', 64*40)))
        raw = read('fx_frames', stat['audio']*2)
    (out/'sent-s16le.pcm').write_bytes(raw)
    (out/'trace.json').write_text(json.dumps(dict(stat=stat, starts=starts, rows=[r for r in rows if r[0]]), indent=2)+'\n')
    return stat, starts, rows, raw

def check_wave(out, sent, report):
    with wave.open(str(out/'pl041.wav'),'rb') as f:
        assert (f.getnchannels(),f.getframerate(),f.getsampwidth())==(2,44100,2)
        stereo = pcm(f.readframes(f.getnframes()))
    left, right = stereo[::2], stereo[1::2]
    assert left==right, 'stereo channel discontinuity'
    # AC97 is set to 22050 Hz. On this 44100 Hz WAV backend every other
    # sample is original, with a linear midpoint between successive frames.
    # QEMU rounds down at conversion (at most one 16-bit step). No per-cue
    # searching, skipping frames, amplitude scaling or time-warping allowed.
    # The backend may leave trailing silence buffered when QEMU terminates.
    end = 2*(report[-1]['start']+report[-1]['samples'])
    assert len(left)>=end+4096 and not any(left[end:]), (end,len(left))
    assert not any(sent[end//2:]), 'unexpected sound after the last effect'
    errors = []
    for i in range(end//2):
        errors.append(left[2*i]-sent[i])
        errors.append(left[2*i+1]-(sent[i]+sent[i+1])//2)
    for entry in report:
        a = 2*entry['start']
        b = a+2*entry['samples']
        delta = errors[a:b]
        power = sum(x*x for x in left[a:b])
        assert power>0, entry
        mse = sum(d*d for d in delta)/len(delta)
        entry.update(first_wav_frame=a, wav_frames=b-a, peak=max(map(abs,left[a:b])),
                     max_abs_error=max(map(abs,delta)), rmse=round(math.sqrt(mse),6),
                     rms=round(math.sqrt(power/len(delta)),3))
        names = ','.join(e['name'] for e in entry['events'])
        print(entry['case'], names, 'frames', b-a, 'peak', entry['peak'],
              'max_error', entry['max_abs_error'], 'rmse', entry['rmse'])
    worst = max(map(abs,errors))
    assert worst<=1, ('PL041 waveform divergence', worst)
    # Check silence separately: a faint extra cue must not be accepted.
    cursor = 0
    for segment in report:
        a = segment['first_wav_frame']
        assert not any(left[cursor:a-1]), ('unexpected audio in gap',cursor,a)
        cursor = a+segment['wav_frames']
    return dict(stereo_equal=True, rate=44100, max_abs_error=worst, checked_frames=end,
                captured_frames=len(left), end_silence=len(left)-end)



def pcm(raw):
    data = array.array('h', raw)
    if sys.byteorder != 'little':
        data.byteswap()
    return data


def verify(groups, out, stat, starts, rows, raw):
    bank = pcm((ROOT/'build/effects.pcm').read_bytes())
    offsets = [int(n) for n in re.findall(r'\d+', (ROOT/'build/effects_bank.h').read_text().split('{')[1])]
    enum = re.findall(r'FX_(\w+)', (ROOT/'src/game/field_sound.h').read_text())
    assert enum == NAMES+['COUNT'] and len(NAMES)==19 and len(offsets)==20
    assert len(bank)==offsets[-1]
    sent = pcm(raw)
    expected = [0]*len(sent)
    row = requests = started = dropped = issued = lost = 0
    report = []
    for case, block, voices in groups:
        for n, batch in enumerate(block):
            r = rows[row]
            row += 1
            words = [((issued+j+1)<<8)|i for j,i in enumerate(batch)]
            issued += len(batch)
            requests += min(4,len(batch))
            lost += max(0,len(batch)-4)
            assert r[1]==words[-1] and list(r[2:6])==(words+[0]*4)[:4], (case,r)
            if n==0:
                at = r[0]
            assert r[0]==at and r[6]==requests, (case,r)
            if n+1<len(block):
                assert r[7:]==(dropped,started,started), (case,r)
        dropped += sum(min(4,len(batch)) for batch in block)-len(voices)
        events = []
        for wanted in voices:
            start, offset, voice = starts[started]
            started += 1
            assert voice in (0,1) and offset == offsets[wanted] and start>=at, (case,wanted,start,offset)
            end = offsets[wanted+1]
            for k,v in enumerate(bank[offset:end]):
                expected[start+k] += v
            events.append(dict(id=wanted, name=NAMES[wanted], voice=voice, bank_offset=offset,
                               start=start, length=end-offset))
        assert r[7:]==(dropped, started, started), (case,r)
        assert events[0]['start']==at and (len(events)==1 or events[1]['start']==at)
        report.append(dict(case=case, batches=block, start=at,
                           samples=max(e['start']+e['length'] for e in events)-at, events=events))
    assert stat['effects']==requests and stat['fxstart']==stat['fxdone']==started
    assert stat['fxdrop']==dropped and len(starts)==started and issued==lost+requests
    assert all(v==min(32767,max(-32768,x)) for v,x in zip(sent,expected)), 'mixer PCM mismatch'
    print(f'ARM FX issued={issued} guest_full={lost} drain={requests} mixer_full={dropped} played={started} PCM=exact', flush=True)
    output = check_wave(out, sent, report)
    result = dict(status='PASS', method='Diagnostic ARM cartridge and kernel, VersatilePB PL041 WAV',
                  issued=issued, guest_full=lost, accepted=requests, mixer_full=dropped,
                  played=started, wav=output, pre_fifo_mismatches=0, segments=report)
    (out/'summary.json').write_text(json.dumps(result,indent=2)+'\n')
    for case in dict.fromkeys(c for c,_,_ in groups):
        print(case,'PASS')


def main():
    if not __debug__:
        raise RuntimeError('Run without -O to enable verification')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('new_folder', type=Path)
    parser.add_argument('--case', choices=sorted({c for c,_,_ in GROUPS}))
    args = parser.parse_args()
    groups = [g for g in GROUPS if not args.case or g[0]==args.case]
    out = args.new_folder.resolve()
    out.mkdir(parents=True, exist_ok=False)
    def sources():
        return {str(f):digest(ROOT/f) for f in ['build/feather.gba','build/kernel.elf',
                'build/effects.pcm','build/effects_bank.h','build/effects.o','src/game/rules.c',
                'src/kernel/main.c','src/kernel/drivers.c','scripts/qa/fx_probe.py']}
    before = sources()
    with tempfile.TemporaryDirectory(prefix='fx-diagnostic-') as d:
        temp = Path(d)
        elf = build(temp,groups)
        provenance = dict(source=before, diagnostic_elf=digest(elf), diagnostic_rom=digest(temp/'build/feather.gba'),
                          qemu=subprocess.check_output(['qemu-system-arm','--version'],text=True).splitlines()[0])
        (out/'provenance.json').write_text(json.dumps(provenance,indent=2)+'\n')
        captured = capture(temp,out,elf)
    assert before==sources()
    verify(groups,out,*captured)


if __name__=='__main__':
    main()
