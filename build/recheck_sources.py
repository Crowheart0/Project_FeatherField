from pathlib import Path
import tempfile,subprocess
folder=Path('docs/creative-evidence')
with tempfile.TemporaryDirectory() as t:
    exe=Path(t)/'check'
    for name in ['creative_balance','creative_frames']:
        subprocess.run(['gcc','-std=c99','-O2','-Isrc/game','-Ibuild/game_assets',str(folder/'probes'/(name+'.c')),'src/game/rules.c','-o',str(exe)],check=True)
        buf=subprocess.check_output([str(exe)])
        (folder/(name+'.txt')).write_bytes(buf)
        print(name,len(buf),buf.splitlines()[-1],flush=True)
