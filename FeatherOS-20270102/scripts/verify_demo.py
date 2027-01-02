"""Check the actual encoded MP4 against the capture-time build; never record media."""
import argparse,hashlib,json,math,pathlib,re,subprocess,sys
from build_stamp import artifacts,current
ROOT=pathlib.Path(__file__).resolve().parents[1]
def probe(path):
    cmd=['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(path)]
    data=json.loads(subprocess.check_output(cmd))
    if 'mp4' not in data['format']['format_name'].split(','):
        raise ValueError('An MP4 container is required')
    def track(kind):
        return next((s for s in data['streams'] if s.get('codec_type')==kind and not s.get('disposition',{}).get('attached_pic')),None)
    video,audio=track('video'),track('audio')
    if not video or not audio:raise ValueError('Expected both video and audio')
    duration=float(video['duration']); sound=float(audio['duration'])
    if not all(math.isfinite(n) and n>0 for n in (duration,sound)) or abs(duration-sound)>0.25:
        raise ValueError('Check the audio and video durations')
    args=['ffmpeg','-nostdin','-v','info','-xerror','-i',str(path),'-map','0:v:0','-map','0:a:0','-af','volumedetect','-f','null','-']
    output=subprocess.run(args,capture_output=True,text=True,check=True)
    level=re.search(r'max_volume: ([-.0-9]+) dB',output.stderr)
    if not level or float(level[1])<=-90:raise ValueError('Empty or silent soundtrack')
    return {'seconds':duration,'audio_seconds':sound,'max_db':float(level[1]),'width':video['width'],'height':video['height']}
def verify(root=ROOT):
    movie=root/'demo.mp4'; receipt=root/'docs/demo-evidence.json'
    if not movie.is_file(): raise ValueError('Missing demo.mp4')
    if not current(root):raise ValueError('Rebuild before checking a demo')
    if not receipt.is_file():raise ValueError('Missing capture record docs/demo-evidence.json')
    data=json.loads(receipt.read_text(encoding='utf8'))
    if data['build']!=artifacts(root):raise ValueError('Video was recorded with a different build')
    with movie.open('rb') as f:sha=hashlib.file_digest(f,'sha256').hexdigest()
    if data['sha256']!=sha:raise ValueError('Edited demo.mp4 differs from the capture record')
    out=probe(movie)
    a,b=data['continuous_seconds']
    if not 0<=a<b<=out['seconds']:raise ValueError('Invalid uncut interval')
    # Duration, signal and version alone cannot prove the origin of the audio.
    return dict(out,sha256=sha,continuous_seconds=[a,b],review=data.get('review',{}))
if __name__=='__main__':
    try:print(json.dumps(verify(),ensure_ascii=False,indent=2))
    except Exception as e:sys.exit('Demo check failed: '+str(e))
