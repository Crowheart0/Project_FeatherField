"""Faults on disposable QEMU instances only. No writes to running VM memory."""
from contextlib import closing
import hashlib
import json
from pathlib import Path
import socket
import struct
import tempfile
import time

from device_audit import ready, fresh_stats, capture
from fieldbook_cases import menu, done
from qemu_session import Session
from upgrade_cases import V3, MAGIC, STRIDE, fixture, V2, title_load, import_slot


def test_launch(out, record):
    with tempfile.TemporaryDirectory() as folder:
        base=Path(folder)
        ram=base/'session.ram'
        errors=[]
        def reject(path, message, extra=None):
            try:
                with Session(out/'unexpected',path,extra=extra):
                    raise AssertionError('unexpected startup')
            except RuntimeError as exc:
                assert message in str(exc),str(exc)
                errors.append(str(exc).replace(folder,'<temp>'))
        with Session(out/'owner',ram) as s:
            ready(s)
            before=s.stats()
            reject(ram,'already running')
            reject(ram,'already running')
            s.press('down')
            after=fresh_stats(s)
            assert s.state()['menu_row']==1 and after['ins']>before['ins'] and after['audio']>before['audio']
        short=base/'short.ram'
        sample=b'incomplete RAM image'
        short.write_bytes(sample)
        reject(short,'too short')
        reject(base,'not a regular file')
        reject(base/'missing'/'game.ram','does not exist')
        reject(ram,'QEMU failed to start',extra=['-machine','invalid-feather-machine'])
        with Session(out/'reopened',ram) as s:
            ready(s)
            s.press('up')
            ok=s.state()['menu_row']==3 and s.stats()['fault']==0
        (out/'refusals.json').write_text(json.dumps(errors,indent=2))
        record('RES-02',ok and len(errors)==6 and short.read_bytes()==sample,
               'exclusive, recoverable launch',f'rejected={len(errors)}, short file intact={short.read_bytes()==sample}, '
               f'owner audio={before["audio"]}->{after["audio"]}, reopened={ok}')


def test_legacy_edges(out,record):
    with tempfile.TemporaryDirectory() as folder:
        path=Path(folder)/'v2.ram'
        fixture(path)
        with path.open('r+b') as f:
            f.seek(V2)
            prefix=f.read(600)
            # Simulate a v2 VM tail that has overrun slot 1. The recoverable
            # progress of slot 0 ends before that boundary. Slot 2 is torn in
            # the middle of the request word, slot 3 has the wrong slot ID.
            f.seek(V2+0x70000)
            f.write(bytes([0xab])*0x8478)
            f.seek(V2+2*0x70000)
            f.write(prefix[:120+94*4+1])
            f.seek(V2+3*0x70000)
            f.write(prefix)
            f.seek(V3+2*STRIDE)
            f.write(bytes(20))
        def old_bank():
            with path.open('rb') as f:
                f.seek(V2)
                return hashlib.sha256(f.read(4*0x70000)).hexdigest()
        before=old_bank()
        with Session(out,path) as s:
            title_load(s)
            flags=[s.state()[f'save_slots_{i}'] for i in range(4)]
            capture(s,'torn-v2')
            for i in (1,2,3):
                for _ in range(4):
                    if s.state()['menu_row']==i:break
                    s.press('down')
                assert s.state()['menu_row']==i
                s.press('a')
                s.until(lambda:s.state()['menu_screen']==2 and s.state()['save_result']==1)
                assert not s.state()['atlas_seen'] and not s.state()['reward_flags']
            import_slot(s,0)
            st=s.state()
        record('IMPORT-07',flags==[1,3,3,3] and st['atlas_seen']==1690 and st['reward_flags']==3
               and old_bank()==before,'bounded historic import',
               f'slots={flags}, recovered atlas={st["atlas_seen"]}, original bank unchanged={old_bank()==before}')


def watch_write(sock,address):
    """Ask QEMU's local debug stub for a write watchpoint, never set registers or RAM."""
    sock.settimeout(5)
    body=f'Z2,{address:x},1'.encode()
    sock.sendall(b'$'+body+b'#'+f'{sum(body)%256:02x}'.encode())
    with sock.makefile('rb') as stream:
        assert stream.read(2)==b'+$', 'watchpoint command not acknowledged'
        data=bytearray()
        for _ in range(256):
            byte=stream.read(1)
            if byte==b'#':break
            if not byte:raise EOFError('debug socket closed')
            data+=byte
        assert int(stream.read(2),16)==sum(data)%256
        sock.sendall(b'+')
        assert data==b'OK',('write watchpoint unavailable',data)


def test_interrupted_save(out,record):
    # The game writes the four records. Freeze just this QEMU on the write
    # at the middle of slot 1. Closing a stopped VM leaves its shared RAM
    # intact and finalizes the device WAV without executing further guest code.
    with tempfile.TemporaryDirectory() as folder:
        path=Path(folder)/'recover.ram'
        debug=Path(folder)/'debug.sock'
        def read_slots():
            with path.open('rb') as f:
                f.seek(V3)
                return [f.read(STRIDE) for _ in range(4)]
        def overwrite(s):
            ready(s)
            s.start_field()
            s.press('right')
            assert s.state()['habitat']==1
            menu(s,1)
            s.press('down')
            s.press('a')
            s.until(lambda:s.state()['menu_screen']==10)
        with Session(out/'seed',path) as s:
            ready(s)
            s.start_field()
            for slot in range(4):
                menu(s,1)
                for _ in range(slot):s.press('down')
                s.press('a')
                done(s)
                s.tap_to_phase('a',1)
            assert all(s.state()[f'save_slots_{i}']>>31 for i in range(4))
        original=read_slots()
        with Session(out/'before',path) as s:
            overwrite(s)
        assert read_slots()==original, 'writes before confirmation'
        with closing(socket.socket(socket.AF_UNIX)) as probe:
            with Session(out/'middle',path,extra=['-gdb',f'unix:{debug},server=on,wait=off']) as s:
                overwrite(s)
                s.qmp('stop')
                probe.connect(str(debug))
                address=V3+STRIDE+0x40000
                watch_write(probe,address)
                s.qmp('cont')
                s.key('ret',100)
                s.until(lambda:not s.qmp('query-status')['running'],timeout=8)
                reason=s.qmp('query-status')['status']
                assert reason=='debug',reason
        broken=read_slots()
        assert all(broken[i]==original[i] for i in (0,2,3))
        assert struct.unpack_from('<I',broken[1])[0]==0 and broken[1][0x40001:]==original[1][0x40001:]
        assert struct.unpack_from('<I',broken[1],20+112+8)[0]==1
        with Session(out/'recover',path) as s:
            title_load(s)
            flags=[s.state()[f'save_slots_{i}'] for i in range(4)]
            capture(s,'broken')
            assert flags[1]==3 and all(flags[i]>>31 for i in (0,2,3)),flags
            s.press('down')
            s.press('a')
            s.until(lambda:s.state()['menu_screen']==2 and s.state()['save_result']==1)
            s.tap_to_phase('b',0)
            s.press('up')
            s.start_field()
            s.press('right')
            menu(s,1)
            s.press('down')
            s.press('a')
            s.until(lambda:s.state()['menu_screen']==10)
            s.press('ret')
            done(s)
        final=read_slots()
        assert all(final[i]==original[i] for i in (0,2,3))
        assert struct.unpack_from('<I',final[1])[0]==MAGIC
        with Session(out/'committed',path) as s:
            title_load(s)
            assert all(s.state()[f'save_slots_{i}']>>31 for i in range(4))
            s.press('down')
            s.press('a')
            done(s)
            s.tap_to_phase('a',1)
            st=s.state()
        checkpoint=dict(stop=reason,offset=hex(address),summaries=flags,habitat=st['habitat'],
                        hashes=[[hashlib.sha256(row).hexdigest() for row in bank]
                                for bank in (original,broken,final)])
        (out/'slots.json').write_text(json.dumps(checkpoint,indent=2))
        record('PERSIST-02',st['habitat']==1 and st['seen']==0 and st['energy']==9,
               'interrupted overwrite and repair',
               f'watchpoint={address:#x}, stop={reason}, interrupted={flags}, unaffected=3/3, reloaded habitat={st["habitat"]}')

