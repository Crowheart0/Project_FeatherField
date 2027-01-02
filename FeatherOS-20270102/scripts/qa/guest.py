"""Link the extra assertions into a private ARM kernel. Never modify the shipping ROM/kernel."""
import ast,subprocess,hashlib,threading,time,tempfile,re
from pathlib import Path
from run import ROOT, command
lock=threading.Lock()
cache=None

def session(source="scripts/qa/guest.c"):
    if source not in ("scripts/qa/guest.c","scripts/qa/story_guest.c"):raise ValueError(source)
    standard=source=="scripts/qa/guest.c"
    global cache
    with lock:
        if standard and cache is not None:return cache
        with tempfile.TemporaryDirectory(prefix='feather-arm-cases-') as d:
            temp=Path(d)
            main=(ROOT/'src/kernel/main.c').read_text()
            marker='game_state_view=(uint32_t)game.ewram;'
            assert marker in main
            (temp/'main.c').write_text(main.replace(marker,marker+' extern void extra_tests(void);extra_tests();'))
            spec=ast.parse((ROOT/'scripts/build.py').read_text())
            src=next(ast.literal_eval(n.value) for n in ast.walk(spec) if isinstance(n,ast.Assign) and getattr(n.targets[0],'id','')=='src')
            src[src.index('src/kernel/main.c')]=str(temp/'main.c')
            src[src.index('src/game/rules.c')]=source
            elf=str(temp/'probe.elf')
            subprocess.run(['arm-none-eabi-gcc','-mcpu=arm926ej-s','-marm','-O2','-std=c99',
                            '-ffreestanding','-fno-builtin','-Wall','-Wextra','-Werror','-DGAME_RULES_KERNEL',
                            '-Isrc/gba','-Isrc/kernel','-Ibuild','-Isrc/game','-nostdlib','-Wl,-z,noexecstack',
                            '-Wl,-T,src/kernel/link.ld',*src,'-lgcc','-o',elf],cwd=ROOT,check=True)
            args=command(audio='none',display='none',mem_path=str(temp/'probe.ram'))
            args[args.index('-kernel')+1]=elf
            serial=temp/'serial.log'
            with subprocess.Popen(args+['-serial','file:'+str(serial)],cwd=ROOT) as proc:
                try:
                    for _ in range(1800):
                        if proc.poll()!=None:raise RuntimeError('probe exited')
                        log=serial.read_text(errors='replace') if serial.exists() else ''
                        if 'READY ROM=' in log:break
                        time.sleep(.05)
                    else:raise TimeoutError(log[-500:])
                finally:proc.terminate();proc.wait(timeout=10)
            assert 'SELFTEST failures=0' in log and 'READY ROM=524288' in log
            if standard:cache=log
            return log

def check(n,out):
    log=session()
    (out/'serial.log').write_text(log)
    line=re.findall(r'^EXTRA Q%02d .*'%n,log,re.M)
    assert len(line)==1,line
    status=line[0].split()[2]
    detail=line[0]
    if n in (13,19,27):
        from qa.layout import visual
        ok=visual(n)
        if not ok:status='FAIL'
        detail+=' / UI '+('PASS' if ok else 'FAIL')
    return dict(_status=status,summary=detail,source='scripts/qa/guest.c',log=str((out/'serial.log').relative_to(ROOT)))
