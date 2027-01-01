import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
import runpy

d = runpy.run_path(str(ROOT / 'scripts' / 'test.py'), run_name='inspect')
hw, core = d['HARDWARE'], d['CORE']
print('CORE', len(core), 'HARDWARE', len(hw), 'total', len(core) + len(hw))
print('has AUDIO-03:', 'AUDIO-03' in hw, '| tail', hw[-4:])
print('audio funcs:', [k for k in d if k.startswith('test_audio')])
