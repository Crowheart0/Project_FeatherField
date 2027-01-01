"""Check captured media and bind relative paths and contents to a test run."""
import hashlib
import json
import wave
from PIL import Image


def check_session(log):
    directory=log.parent
    try:
        with wave.open(str(directory/'audio.wav'),'rb') as wav:
            frames=wav.getnframes()
            if (wav.getframerate(),wav.getnchannels(),wav.getsampwidth())!=(44100,2,2) or not frames:
                raise ValueError('empty or unexpected PCM format')
            if len(wav.readframes(frames))!=frames*4:
                raise ValueError('truncated PCM')
        events=json.loads((directory/'events.json').read_text(encoding='utf-8'))
        if not isinstance(events,list) or (not events and directory.name!='boot'):
            raise ValueError('empty or invalid input log')
        for e in events:
            if not isinstance(e,dict) or not isinstance(e.get('t'),(int,float)):
                raise ValueError('invalid event time')
            if not ((isinstance(e.get('key'),str) and isinstance(e.get('hold_ms'),(int,float))) or
                    (isinstance(e.get('keys'),list) and isinstance(e.get('down'),bool))):
                raise ValueError('invalid key event')
    except (ValueError,OSError,wave.Error,EOFError) as exc:
        raise ValueError(f'bad session {directory.name}: {exc}') from exc


def manifest(folder):
    result={}
    for path in sorted(folder.rglob('*')):
        if not path.is_file() or path.name in ('.feather-run-complete','progress.json'):
            continue
        rel=path.relative_to(folder).as_posix()
        if path.suffix in ('.png','.ppm'):
            try:
                with Image.open(path) as im:
                    im.load()
                    if im.format!=path.suffix[1:].upper() or im.size!=(640,480):
                        raise ValueError('unexpected screenshot format or size')
            except (ValueError,OSError) as exc:
                raise ValueError(f'bad screenshot {rel}: {exc}') from exc
        result[rel]={'bytes':path.stat().st_size,'sha256':hashlib.sha256(path.read_bytes()).hexdigest()}
    return result
