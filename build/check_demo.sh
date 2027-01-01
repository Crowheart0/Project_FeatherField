#!/bin/bash
cd /mnt/d/files/OS/final/524030910003_王练文_Project/524030910003_王练文_Project || exit 1
tail -4 /tmp/demo.log
ls -l demo.mp4
ffprobe -v error -show_entries format=duration,size -show_entries stream=codec_type,codec_name -of default=nw=1 demo.mp4
python3 - <<'PY'
import json
m = json.load(open('tests/demo/manifest.json'))
print('drift', m['drift_seconds'], 'audio', m['audio_duration'], 'frames', len(m['frames']))
print('author ok', '王练文' in json.dumps(m, ensure_ascii=False) or 'author' in m)
PY
