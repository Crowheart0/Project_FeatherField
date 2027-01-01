"""One-off GTK startup probe with a project-owned temporary directory."""
import os
from pathlib import Path
import subprocess
import sys
import time

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / 'scripts'))
from run import command

temporary = root / 'build/gui-tmp'
temporary.mkdir(exist_ok=True)
env = dict(os.environ, TMPDIR=str(temporary))
log_path = root / 'build/gui-startup-check.log'
with log_path.open('w') as log:
    process = subprocess.Popen(command() + ['-serial', 'stdio'], cwd=root, env=env,
                               stdin=subprocess.DEVNULL, stdout=log, stderr=log)
    try:
        time.sleep(6)
        alive = process.poll() is None
    finally:
        if process.poll() is None:
            process.terminate()
            process.wait(timeout=5)
data = log_path.read_text(errors='replace')
stats = [line for line in data.splitlines() if line.startswith('STAT ')]
assert alive and 'SELFTEST failures=0' in data and len(stats) >= 2, data[-4000:]
assert 'No space left on device' not in data and 'Gtk:ERROR' not in data, data[-4000:]
print('PASS: GTK + PulseAudio startup remained alive; ARM self-tests passed; temporary directory override removed GTK crash.')
print(stats[-1])
print('Audio backend warnings:', sum('pulseaudio:' in line for line in data.splitlines()))
