#!/usr/bin/python3
"""Isolated debug kernel only. Source instance and user disks are never written."""
from pathlib import Path
import json,sys,hashlib,time,subprocess,tempfile,shutil,os
from PIL import Image
root=Path.cwd()
out=Path(sys.argv[1]).resolve()
out.mkdir(parents=True,exist_ok=False)
with tempfile.TemporaryDirectory() as tmp:
    p=Path(tmp)
    for part in ('src','scripts','tests','build','resources','docs'):
        for item in (root/part).rglob('*'):
            if not item.is_file():continue
            path=item.relative_to(root)
            if part in ('tests','build') and len(path.parts)>2:continue
            if item.suffix in ('.ram','.sav','.lock','.pyc') or item.name=='saves.bin':continue
            (p/path).parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(item,p/path)
    os.chdir(p)
    probe=p/'src/kernel/main.c'
    text=probe.read_text()
    before="if(command=='D') {diagnostic=!diagnostic;hud();uart_puts(\"EVENT MONITOR\\n\");}"
    after="if(command=='D') {game.fault=1;game.keys_read=0;uart_puts(\"TEST INJECTED GUEST STOP\\n\");}"
    assert text.count(before)==1
    probe.write_text(text.replace(before,after))
    with (out/'build.log').open('w') as log:
        subprocess.run(['/usr/bin/python3','-B','scripts/build.py'],stdout=log,stderr=subprocess.STDOUT,check=True)
    assert (p/'build/feather.gba').read_bytes()==(root/'build/feather.gba').read_bytes()
    sys.path.insert(0,str(p/'scripts'))
    from qemu_session import Session
    from device_audit import ready
    from qa.device import snap
    all_rows=[]
    for name in ('direct','resave','saturated'):
        with Session(out/name) as s:
            ready(s);s.start_field();time.sleep(.7);snap(s);time.sleep(.3)
            def watch(tag):
                raw=s.screenshot(tag+'.ppm')
                with Image.open(raw) as im:
                    im.save(out/name/(tag+'.png'))
                    stripe=im.crop((200,17,625,32))
                    return hashlib.sha256(stripe.tobytes()).hexdigest()
            base=watch('healthy')
            s.key('f10',60);s.until(lambda:'FAULT code=' in s.log(),timeout=8);time.sleep(.6)
            warning=watch('stop')
            if name=='saturated':
                for _ in range(17):
                    s.set_keys({'a'},True);time.sleep(.075);s.set_keys({'a'},False);time.sleep(.075)
                s.until(lambda:s.stats()['kq']==32,timeout=6)
            if name=='resave':
                s.key('f5',70)
                s.until(lambda:'EVENT SNAPSHOT BLOCKED' in s.log())
            time.sleep(1.3);before=s.stats()
            s.key('f9',80);time.sleep(3)
            after=s.stats();new=watch('result')
            row=dict(case=name,ack='EVENT SNAPSHOT RESTORED' in s.log(),fault=after['fault'],before_q=before['kq'],after_q=after['kq'],system_queue=after['iq'],healthy=base,warning=warning,result=new,warning_visible=base!=warning and new==warning)
            print(name,row['ack'],row['fault'],row['before_q'],row['after_q'],row['system_queue'],row['warning_visible'],flush=True)
            all_rows.append(row)
            (out/'checks.json').write_text(json.dumps(all_rows,indent=2))
            assert row['ack'] and not row['fault'] and base==new!=warning and after['kq']==0, row
    os.chdir(root)
