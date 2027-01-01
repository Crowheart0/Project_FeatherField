#!/usr/bin/env python3
"""Build and run the state/renderer regressions without touching player saves."""
import hashlib,json,subprocess,tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main():
    out=ROOT/'tests/field-update';out.mkdir(exist_ok=True)
    preview=ROOT/'build/preview_ui';preview.mkdir(exist_ok=True)
    cases=[
        ('rules',['src/game/rules.c','tests/game_rules_test.c'],[]),
        ('activities',['tests/field_activity_test.c'],[]),
        ('ecology',['tests/ecology_test.c','src/game/rules.c'],[]),
        ('exit-prompt',['tests/exit_prompt_test.c','src/game/rules.c'],[]),
        ('map-flush',['tests/map_flush_render.c','src/game/rules.c'],[]),
        ('trail-balance',['tests/trail_balance.c','src/game/rules.c'],[]),
        ('deck-art',['tests/deck_render_test.c','src/game/rules.c'],[]),
        ('upgrade-ui',['tests/upgrade_render_test.c','src/game/rules.c'],[]),
        ('ui-pages',['tests/ui_pages_render_test.c','src/game/rules.c'],[]),
        ('sea-rules',['tests/sea_rules_test.c','src/game/rules.c'],[]),
        ('sea-render',['tests/sea_render_test.c','src/game/rules.c'],[]),
        ('field-flow',['tests/field_flow_test.c','src/game/rules.c'],[]),
        ('watch-compositor',['tests/watch_render_test.c','src/game/rules.c'],[]),
        ('screen-preview',['src/game/preview.c','src/game/rules.c'],[str(preview)])]
    records=[]
    with tempfile.TemporaryDirectory(prefix='feather-native-') as folder:
        for name,sources,args in cases:
            exe=Path(folder)/name
            subprocess.run(['gcc','-std=c99','-O2','-Wall','-Wextra','-Werror',
                            '-Wno-unused-function','-Ibuild/game_assets',*sources,'-o',str(exe)],cwd=ROOT,check=True)
            result=subprocess.run([str(exe),*args],cwd=ROOT,text=True,capture_output=True)
            if result.returncode: print(result.stdout+result.stderr,flush=True)
            result.check_returncode()
            records.append({'name':name,'status':'PASS','output':result.stdout.strip()})
            print('PASS '+name+': '+result.stdout.strip())
    (out/'native.json').write_text(json.dumps({
        'sha256_rom':hashlib.sha256((ROOT/'build/feather.gba').read_bytes()).hexdigest(),
        'checks':records},indent=2)+'\n')
if __name__=='__main__':main()
