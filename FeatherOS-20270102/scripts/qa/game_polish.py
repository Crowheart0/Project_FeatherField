#!/usr/bin/env python3
"""Cartridge host checks. Run after build.py, optionally with one CART-01..05.

These inspect the ARM ELF and exercise the real C renderer in a disposable
native process. They do not run devices or substitute for kernel/QEMU tests.
"""
import argparse
import os
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
CASES = ('CART-01', 'CART-02', 'CART-03', 'CART-04', 'CART-05')


def check_memory():
    nm = os.environ.get('CROSS_COMPILE', 'arm-none-eabi-') + 'nm'
    symbols = {}
    for line in subprocess.check_output([nm, '-Sn', 'build/game.elf'], cwd=ROOT, text=True).splitlines():
        cols = line.split()
        if cols and cols[-1] in ('game_state', 'sea_prints', 'focus_work', '__bss_end'):
            assert cols[-1] not in symbols, line
            symbols[cols[-1]] = (int(cols[0], 16), int(cols[1], 16) if len(cols) == 4 else 0)
    assert symbols['game_state'] == (0x02000000, 3584), symbols
    album, size = symbols['sea_prints']
    assert size == 12*48*48*2 and album >= 0x02000000+3584, symbols
    # For the course toolchain, also check the exact historical plate offset.
    # build.py independently binds the importer to the current ELF.
    assert album == 0x02017f64, symbols
    assert symbols['focus_work'][1] == 104*62*2, symbols
    end = symbols['__bss_end'][0]
    assert album + size <= end and 0x02040000-end >= 8192, symbols
    print(f'CART-01 PASS state=3584 album={album:#x}+{size} free={0x02040000-end}', flush=True)


TRACE = r'''
static char words[160][96];
static unsigned lines;
static void log_text(const char *s) {
    if(lines<160)snprintf(words[lines++],sizeof words[0],"%s",s);
    else bad++;
}
static int contains(const char *s) {
    for(unsigned i=0;i<lines;i++)if(strstr(words[i],s))return 1;
    return 0;
}
static void fresh(const char *s,int n) {page(s,n);lines=0;}
#define CHECK(c) do {if(!(c)){fprintf(stderr,"%s:%d %s\n",label,__LINE__,#c);bad++;}}while(0)
'''

CHECKS = r'''
static void caches(volatile GameState *g) {
    static Color frame[240*160];
    for(unsigned m=0;m<12;m++)for(unsigned slot=0;slot<9;slot++) {
        rules_init(g);g->map_book=g->region=g->trip_region=m;
        g->selection=slot%3;g->habitat=slot/3;g->filter=slot%3;
        g->time=birds[region_species(m,slot)].preferred;g->day=g->time+1;
        g->phase=PLAY;g->idle_ticks=32;
        fresh("before",9*m+slot);redraw();
        memcpy(frame,preview_pixels,sizeof frame);
        for(unsigned moving=0;moving<2;moving++){
            /* Both actual blur paths must overwrite the scratch tile. */
            g->airborne=moving;g->phase=moving?FRAMING:FOCUS;
            focus_cached_bird=flight_cached_bird=0;
            fresh("blur",9*m+slot);redraw();
            g->airborne=0;g->phase=PLAY;
            fresh("return",9*m+slot);redraw();
            CHECK(!memcmp(frame,preview_pixels,sizeof frame));
            field_idle();
            CHECK(!memcmp(frame,preview_pixels,sizeof frame));
        }
    }
}
static void local(volatile GameState *g) {
    for(unsigned m=0;m<12;m++){
        rules_init(g);g->book_page=1;g->book_region=m;g->phase=FIELD_BOOK;
        fresh("unstamped",m);book_screen();
        CHECK(contains("WAIT IN FIND") && !contains("STAMPED / NEXT"));
        g->trail_marks=1u<<m;
        for(unsigned i=0;i<30;i++)g->behavior[i]=behavior_possible(i);
        fresh("complete",m);book_screen();CHECK(contains("ALL LOCAL POSES FOUND"));
        for(unsigned slot=0;slot<9;slot++){
            unsigned id=region_species(m,slot);
            for(unsigned t=0;t<3;t++){
                if(birds[id].cost==3 && birds[id].preferred!=t)continue;
                unsigned pose=species_activity(id,slot/3,t);
                for(unsigned air=0;air<2;air++){
                    unsigned p=air?FIELD_FLUTTER:pose,old=g->behavior[id];
                    CHECK(old&(1u<<p));g->behavior[id]=old&~(1u<<p);
                    fresh("local-gap",9*m+slot);book_screen();
                    CHECK(contains("STAMPED / NEXT") && contains(birds[id].name));
                    CHECK(contains(habitat_names[slot/3]) && contains(actions[p]));
                    CHECK(g->behavior[id]==(old&~(1u<<p)));
                    g->behavior[id]=old;
                }
            }
        }
    }
}
static void sea(volatile GameState *g) {
    rules_init(g);g->phase=SEAWATCH;g->sea_route=1;g->sea_day=1;
    g->deck_hint=1;g->squad=1;g->flock[0].species=31;g->flock[0].state=SEA_MARK;
    for(int scope=0;scope<2;scope++)for(int dy=-36;dy<=28;dy++){
        int limit=scope?14:26;
        g->scope=scope;g->flock[0].x=120*16;g->flock[0].y=80+dy;
        fresh("outer",dy);seawatch_hud();
        CHECK(contains("HERE") && contains("BROWN WING"));
        CHECK(contains("HIGH / MARK ONLY")==(dy< -limit));
        CHECK(contains("LOW / MARK ONLY")==(dy>limit));
    }
    g->sea_route=0;fresh("inner",0);seawatch_hud();CHECK(!contains("MARK ONLY"));
    rules_init(g);g->photo_mode=4;
    for(unsigned id=30;id<39;id++){
        fresh("sea-gap",id);print_detail(id);
        CHECK(contains(id==30||id==32||id==34||id==35?"OUTER ROUTE":"EITHER ROUTE"));
        CHECK(contains(id==36?"NIGHT / OUTER ALSO BY DAY":id>=37?"ALL THREE WATCHES":"DAY OR LATE"));
    }
}
static void latest(volatile GameState *g) {
    rules_init(g);g->phase=FIELD_BOOK;g->last_id=1;
    PhotoPrint p={1u|(FIELD_SING<<2),0x14a5294u,1};
    g->photo[0]=p.meta;g->last_print=g->prints[0][FIELD_SING]=p;
    g->behavior[0]=1u<<FIELD_SING;
    fresh("latest-score",0);album_print(0);CHECK(contains("LAST") && contains("100"));
    fresh("other-bird",1);album_print(1);CHECK(!contains("LAST"));
    g->photo_detail=1;
    for(unsigned f=0;f<16;f++)for(unsigned pin=0;pin<2;pin++){
        g->improved=f;g->favorite=pin;g->pinned_print=p;
        g->photo_mode=PRINT_LAST;fresh("latest",f);print_detail(0);
        CHECK(contains("NEW POSE")==!!(f&8) && contains("BEST")==!!(f&2));
        CHECK(contains(pin?"A UNPIN":"A PIN"));
        g->photo_mode=PRINT_BEST;fresh("best",f);print_detail(0);
        CHECK(!contains("NEW POSE") && !contains("NEW BEST") && contains("TAB LAST"));
    }
}
int main(int argc,char **argv) {
    if(argc!=2)return 2;
    if(!strcmp(argv[1],"CART-02"))caches(&game_state);
    else if(!strcmp(argv[1],"CART-03"))local(&game_state);
    else if(!strcmp(argv[1],"CART-04"))sea(&game_state);
    else if(!strcmp(argv[1],"CART-05"))latest(&game_state);
    else return 2;
    printf("%s %s pages=%d errors=%d\n",argv[1],bad?"FAIL":"PASS",pages,bad);
    return bad!=0;
}
'''


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('case', nargs='?', choices=CASES)
    selected = parser.parse_args().case
    if selected in (None, CASES[0]):
        check_memory()
        if selected:
            return
    # Use layout.py's clipping/overlap detector on a private instrumented copy.
    hook = 'static void text(int x,int y,const char *s,Color c,int scale) {'
    game = (ROOT/'src/game/game.c').read_text()
    assert game.count(hook) == 1
    game = game.replace(hook, hook+'probe(x,y,s,scale);log_text(s);')
    with tempfile.TemporaryDirectory(prefix='cartridge-') as d:
        source, exe = Path(d)/'check.c', Path(d)/'check'
        source.write_text('#define GAME_PREVIEW\n'+(HERE/'layout.c').read_text()+TRACE+game+CHECKS)
        subprocess.run(['gcc', '-std=c99', '-O2', '-Isrc/game', '-Ibuild/game_assets',
                        source, 'src/game/rules.c', '-o', exe], cwd=ROOT, check=True)
        for case in CASES[1:]:
            if selected is None or selected == case:
                subprocess.run([exe, case], cwd=ROOT, check=True)


if __name__ == '__main__':
    main()
