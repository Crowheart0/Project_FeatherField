#!/usr/bin/env python3
import argparse,os,re,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def command(audio='pa',display='gtk',wav=None):
    version=subprocess.check_output(['qemu-system-arm','--version'],text=True)
    match=re.search(r'version (\d+)\.(\d+)',version)
    if not match or tuple(map(int,match.groups()))<(8,2):raise RuntimeError('QEMU >= 8.2 required')
    backend=f'wav,id=sound,path={wav},out.frequency=44100,out.channels=2,out.format=s16' if wav else f'{audio},id=sound'
    return ['qemu-system-arm','-M','versatilepb,audiodev=sound','-cpu','arm926','-m','128M',
            '-kernel',str(ROOT/'build/kernel.elf'),'-audiodev',backend,'-display',display,'-nic','none','-no-reboot']
def main():
    p=argparse.ArgumentParser();p.add_argument('--audio',default='pa',choices=['pa','alsa','sdl','none']);p.add_argument('--display',default='gtk');p.add_argument('--wav');a=p.parse_args()
    os.execvp('qemu-system-arm',command(a.audio,a.display,a.wav)+['-serial','stdio'])
if __name__=='__main__':main()
