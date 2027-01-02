#!/usr/bin/python3
"""From a built tree run python3 /path/to/land_checks.py NEW_OUTPUT_DIRECTORY.
No player disk, source, ROM, or prior evidence is used as output.
"""
from pathlib import Path
import shutil,sys,tempfile,subprocess
root=Path.cwd()
tools=Path(__file__).resolve().parent
output=Path(sys.argv[1]).resolve()
output.mkdir(parents=True,exist_ok=False)
with tempfile.TemporaryDirectory(prefix='land-verify-') as td:
    p=Path(td)
    # Run the independent renderer and ARM checks even when one group fails.
    prefix='#define GAME_PREVIEW\n'+(root/'scripts/qa/layout.c').read_text()+'''
static char found[128][128];static int found_n;
static void track_text(const char *s) {
    if(found_n<128)snprintf(found[found_n++],sizeof(found[0]),"%s",s);
}
'''
    hook='static void text(int x,int y,const char *s,Color c,int scale) {'
    rect='static void rect(int x,int y,int w,int h,Color c) {'
    game=(root/'src/game/game.c').read_text()
    assert game.count(hook)==game.count(rect)==1
    game=game.replace(hook,hook+'probe(x,y,s,scale);track_text(s);')
    game=game.replace(rect,rect+' if(w>=5 && h>=7) for(int j=y;j<y+h;j++)for(int i=x;i<x+w;i++)if((unsigned)i<240 && (unsigned)j<160)occupied[j*240+i]=0;')
    (p/'renderer.c').write_text(prefix+game+'\n'+(tools/'land_render.c').read_text())
    result=subprocess.run(['gcc','-std=c99','-O2','-Isrc/game','-Ibuild/game_assets',p/'renderer.c','src/game/rules.c','-o',p/'uitest'],capture_output=True,text=True)
    if result.returncode==0:result=subprocess.run([p/'uitest'],capture_output=True,text=True)
    (output/'render.log').write_text(result.stdout+result.stderr)
    print((result.stdout+result.stderr)[:1500],flush=True)
    # Build the diagnostic kernel in isolation. Only read the original build.
    for part in ('scripts','tests','src','build'):
        for f in (root/part).rglob('*'):
            if not f.is_file():continue
            rel=f.relative_to(root)
            if part=='build' and len(rel.parts)>2 and rel.parts[1]!='game_assets': continue
            if part=='tests' and len(rel.parts)>2:continue
            if f.suffix in ('.ram','.sav','.pyc','.log','.ppm') or f.name=='saves.bin':continue
            if str(rel)=='scripts/qa/story_guest.c':continue
            (p/rel).parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(f,p/rel)
    shutil.copyfile(tools/'land_guest.c',p/'scripts/qa/story_guest.c')
    inner="import sys;sys.path.insert(0,'scripts');from qa.guest import session;print(session('scripts/qa/story_guest.c'))"
    g=subprocess.run([sys.executable,'-B','-c',inner],cwd=p,capture_output=True,text=True)
    (output/'arm.log').write_text(g.stdout+g.stderr)
    if g.returncode:print(g.stderr[-1800:])
    lines=[line for line in g.stdout.splitlines() if line.startswith('EXTRA LAND-')]
    print('\n'.join(lines))
    assert not g.returncode and 'SELFTEST failures=0' in g.stdout
    assert len(lines)==4 and all(' PASS ' in line for line in lines)
    assert not result.returncode
