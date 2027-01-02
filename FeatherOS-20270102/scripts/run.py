#!/usr/bin/env python3
import argparse,fcntl,os,re,shutil,stat,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
RAM_BYTES=128*1024*1024
os.environ.setdefault('PULSE_LATENCY_MSEC','30')  # keep field effects snappy under PulseAudio
class RamLock(int):
    """Retain both the inode lock and the older launcher's sidecar lock."""
    def __new__(cls,image,sidecar):
        value=int.__new__(cls,image)
        value.sidecar=sidecar
        return value

def acquire_ram_lock(mem_path):
    """Serialize creation by pathname, then serialize writers by inode."""
    try:path=Path(mem_path).expanduser().resolve()
    except (OSError,RuntimeError) as exc:
        raise RuntimeError('Cannot resolve the RAM image path') from exc
    parent=path.parent
    if not parent.is_dir():
        raise RuntimeError(f'Cannot start Feather Field: RAM directory does not exist: {parent}')
    if not os.access(parent,os.W_OK|os.X_OK):
        raise RuntimeError(f'Cannot start Feather Field: RAM directory is not writable: {parent}')
    if path.exists():
        if not path.is_file():
            raise RuntimeError(f'Cannot start Feather Field: RAM path is not a regular file: {path}')
    try:
        free=shutil.disk_usage(parent).free
        if free<RAM_BYTES:
            raise RuntimeError(f'Cannot start Feather Field: not enough free disk space in {parent} ({free} bytes free, need {RAM_BYTES})')
    except OSError:
        pass
    lock_path=path.with_name(path.name+'.lock')
    opened=[]
    try:
        for target in (lock_path,path):
            fd=os.open(target,os.O_CREAT|os.O_RDWR|os.O_NOFOLLOW|os.O_NONBLOCK,0o600)
            opened.append(fd)
            if not stat.S_ISREG(os.fstat(fd).st_mode):
                raise RuntimeError(f'Cannot start Feather Field: not a regular file: {target}')
            fcntl.flock(fd,fcntl.LOCK_EX|fcntl.LOCK_NB)
        size=os.fstat(fd).st_size
        if size not in (0,RAM_BYTES):
            reason='too short' if size<RAM_BYTES else 'too long'
            raise RuntimeError(f'Cannot start Feather Field: RAM file is {reason} ({size} bytes, need {RAM_BYTES}): {path}')
        result=RamLock(fd,opened[0])
        opened.clear()
        return result
    except BlockingIOError as exc:
        raise RuntimeError(f'Feather Field is already running with this RAM image: {path}. Close the other window or pass a different --ram path.') from exc
    except OSError as exc:
        raise RuntimeError(f'Cannot open or lock RAM image {path}: {exc}') from exc
    finally:
        for fd in reversed(opened):os.close(fd)
def release_ram_lock(fd):
    if fd is None:return
    try:os.close(fd)
    finally:
        if isinstance(fd,RamLock):os.close(fd.sidecar)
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
    args=command(a.audio,a.display,a.wav,str(Path(mem).expanduser().resolve()))
    for held in (int(fd),fd.sidecar):os.set_inheritable(held,True)
    os.execvp('qemu-system-arm',args+['-serial','stdio'])
if __name__=='__main__':main()
