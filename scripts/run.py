#!/usr/bin/env python3
import argparse,fcntl,os,re,shutil,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
RAM_BYTES=128*1024*1024
os.environ.setdefault('PULSE_LATENCY_MSEC','30')  # keep field effects snappy under PulseAudio
def acquire_ram_lock(mem_path):
    """Preflight the RAM image and hold an exclusive non-blocking lock.

    The lock file lives next to the image.  The descriptor is returned so the
    caller can keep it open for the lifetime of the emulator; close() releases
    it.  A second launch on the same image gets a clear message instead of two
    processes writing the same guest RAM.
    """
    path=Path(mem_path).expanduser()
    parent=path.parent
    if not parent.is_dir():
        raise RuntimeError(f'Cannot start Feather Field: RAM directory does not exist: {parent}')
    if not os.access(parent,os.W_OK|os.X_OK):
        raise RuntimeError(f'Cannot start Feather Field: RAM directory is not writable: {parent}')
    if path.exists():
        if not path.is_file():
            raise RuntimeError(f'Cannot start Feather Field: RAM path is not a regular file: {path}')
        size=path.stat().st_size
        if 0<size<RAM_BYTES:
            raise RuntimeError(f'Cannot start Feather Field: RAM file is too short ({size} bytes, need {RAM_BYTES}): {path}')
    try:
        free=shutil.disk_usage(parent).free
        if free<RAM_BYTES:
            raise RuntimeError(f'Cannot start Feather Field: not enough free disk space in {parent} ({free} bytes free, need {RAM_BYTES})')
    except OSError:
        pass
    lock_path=path.with_name(path.name+'.lock')
    try:
        fd=os.open(lock_path,os.O_CREAT|os.O_RDWR,0o600)
    except OSError as exc:
        raise RuntimeError(f'Cannot start Feather Field: cannot create lock file {lock_path}: {exc}') from exc
    try:
        fcntl.flock(fd,fcntl.LOCK_EX|fcntl.LOCK_NB)
    except BlockingIOError as exc:
        os.close(fd)
        raise RuntimeError(f'Feather Field is already running with this RAM image: {path}. Close the other window or pass a different --ram path.') from exc
    return fd
def release_ram_lock(fd):
    if fd is None:return
    try:
        fcntl.flock(fd,fcntl.LOCK_UN)
    finally:
        os.close(fd)
def command(audio='pa',display='gtk',wav=None,mem_path=None,extra=None):
    version=subprocess.check_output(['qemu-system-arm','--version'],text=True)
    match=re.search(r'version (\d+)\.(\d+)',version)
    if not match or tuple(map(int,match.groups()))<(8,2):raise RuntimeError('QEMU >= 8.2 required')
    if wav:wav=str(wav).replace(',',',,')
    backend=f'wav,id=sound,path={wav},out.frequency=44100,out.channels=2,out.format=s16' if wav else f'{audio},id=sound'
    if mem_path is None: mem_path=str(ROOT/'saves.bin')
    mem_path=str(mem_path).replace(',',',,')
    args=['qemu-system-arm','-M','versatilepb,memory-backend=featherram,audiodev=sound',
            '-object',f'memory-backend-file,id=featherram,size=128M,mem-path={mem_path},share=on',
            '-cpu','arm926','-m','128M',
            '-kernel',str(ROOT/'build/kernel.elf'),'-audiodev',backend,'-display',display,'-nic','none','-no-reboot']
    return args+(list(extra) if extra else [])
def main():
    p=argparse.ArgumentParser();p.add_argument('--audio',default='pa',choices=['pa','alsa','sdl','none']);p.add_argument('--display',default='gtk');p.add_argument('--wav');p.add_argument('--ram',dest='mem_path',default=None);a=p.parse_args()
    mem=a.mem_path or str(ROOT/'saves.bin')
    try: fd=acquire_ram_lock(mem)
    except RuntimeError as exc:
        p.exit(1,str(exc)+'\n')
    os.set_inheritable(fd,True)
    os.execvp('qemu-system-arm',command(a.audio,a.display,a.wav,a.mem_path)+['-serial','stdio'])
if __name__=='__main__':main()
