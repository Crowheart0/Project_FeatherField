from pathlib import Path

p=Path('scripts/run.py'); t=p.read_text(encoding='utf-8')
t=t.replace("def command(audio='pa',display='gtk',wav=None,mem_path=None):","def command(audio='pa',display='gtk',wav=None,mem_path=None,extra=None):")
old="""    return ['qemu-system-arm','-M','versatilepb,memory-backend=featherram,audiodev=sound',
            '-object',f'memory-backend-file,id=featherram,size=128M,mem-path={mem_path},share=on',
            '-cpu','arm926','-m','128M',
            '-kernel',str(ROOT/'build/kernel.elf'),'-audiodev',backend,'-display',display,'-nic','none','-no-reboot']"""
new="""    args=['qemu-system-arm','-M','versatilepb,memory-backend=featherram,audiodev=sound',
            '-object',f'memory-backend-file,id=featherram,size=128M,mem-path={mem_path},share=on',
            '-cpu','arm926','-m','128M',
            '-kernel',str(ROOT/'build/kernel.elf'),'-audiodev',backend,'-display',display,'-nic','none','-no-reboot']
    return args+(list(extra) if extra else [])"""
assert old in t
p.write_text(t.replace(old,new,1),encoding='utf-8')

p=Path('scripts/qemu_session.py'); t=p.read_text(encoding='utf-8')
t=t.replace("    def __init__(self,folder,ram_path=None):","    def __init__(self,folder,ram_path=None,extra=None):")
t=t.replace("mem_path=str(self.ram))+['-serial',f'file:{self.logpath}',","mem_path=str(self.ram),extra=extra)+['-serial',f'file:{self.logpath}',")
p.write_text(t,encoding='utf-8')
print('harness extra patched')
