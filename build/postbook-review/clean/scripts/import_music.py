#!/usr/bin/env python3
"""Convert a supplied AI-generated track; does not pretend to generate model audio."""
import argparse, array, datetime, hashlib, json, math, subprocess, tempfile, wave
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
RATE=22050
def load_pcm(path):
    with wave.open(str(path)) as w:
        if (w.getnchannels(),w.getsampwidth(),w.getframerate())!=(1,2,RATE):
            raise ValueError('Expected 22050Hz mono S16 WAV')
        pcm=array.array('h',w.readframes(w.getnframes()))
    if not RATE*8<=len(pcm)<=RATE*120:raise ValueError('Music must be 8..120 seconds')
    if math.sqrt(sum(x*x for x in pcm)/len(pcm))<100:raise ValueError('Track is silent or too quiet')
    return pcm
def loop_crossfade(pcm,seconds=1):
    count=min(int(RATE*seconds),len(pcm)//4)
    # Rotate the seam into a blended overlap, preserving all middle samples.
    mixed=array.array('h')
    for i in range(count):
        a=i/max(1,count-1)
        mixed.append(round(pcm[len(pcm)-count+i]*(1-a)+pcm[i]*a))
    return mixed+pcm[count:len(pcm)-count]
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('input',type=Path)
    p.add_argument('--provider',required=True);p.add_argument('--model',default='unknown')
    p.add_argument('--prompt-file',type=Path);p.add_argument('--source-url',default='not supplied')
    p.add_argument('--seconds',type=float,default=60);p.add_argument('--output-dir',type=Path,default=ROOT/'resources/music')
    a=p.parse_args()
    if not 9<=a.seconds<=120:p.error('--seconds must be 9..120')
    with tempfile.TemporaryDirectory(prefix='feather-music-') as temp:
        converted=Path(temp)/'converted.wav'
        subprocess.run(['ffmpeg','-y','-v','error','-i',str(a.input.resolve()),'-t',str(a.seconds),
                        '-af','loudnorm=I=-22:TP=-3:LRA=7','-ar',str(RATE),'-ac','1','-c:a','pcm_s16le',str(converted)],check=True)
        source=load_pcm(converted)
        if len(source)<RATE*9:raise ValueError('At least 9 seconds are required for an 8-second loop')
        pcm=loop_crossfade(source);out=a.output_dir.resolve();out.mkdir(parents=True,exist_ok=True)
        target=out/'nature-loop.wav'
        with wave.open(str(target),'wb') as w:w.setparams((1,2,RATE,0,'NONE','not compressed'));w.writeframes(pcm.tobytes())
        load_pcm(target)
        metadata={'title':'Dawn in the Canopy','provider':a.provider,'model':a.model,'source_url':a.source_url,
                  'prompt':a.prompt_file.read_text() if a.prompt_file else 'not supplied',
                  'imported_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
                  'source_sha256':hashlib.sha256(a.input.read_bytes()).hexdigest(),
                  'output_sha256':hashlib.sha256(target.read_bytes()).hexdigest(),
                  'processing':'mono 22050Hz S16; loudnorm -22 LUFS; 1-second overlap crossfade',
                  'duration_seconds':len(pcm)/RATE,'license':'Verify with the source account; not inferred by this script'}
        (out/'provenance.json').write_text(json.dumps(metadata,ensure_ascii=False,indent=2)+'\n')
        print(f'Imported {target}: {len(pcm)/RATE:.2f}s. Rebuild and run QEMU tests before use.')
if __name__=='__main__':main()
