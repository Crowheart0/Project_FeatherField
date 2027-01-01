import re
from pathlib import Path

ROOT = Path(".")

def patch(path, old, new, count=1):
    p = ROOT / path
    t = p.read_text(encoding="utf-8")
    assert old in t, f"anchor missing in {path}: {old[:60]!r}"
    p.write_text(t.replace(old, new, count), encoding="utf-8")
    print("patched", path)

# ---------------------------------------------------------------- A: composer
patch("scripts/compose_region_music.py",
      "TRACKS = ('nature-loop.wav', 'lake-reeds.wav', 'mountain-echo.wav', 'snow-bells.wav',\n          'homeward.wav')",
      "TRACKS = ('nature-loop.wav', 'lake-reeds.wav', 'mountain-echo.wav', 'snow-bells.wav',\n          'homeward.wav', 'seawatch.wav')")

patch("scripts/compose_region_music.py",
      "def main():",
      '''def seawatch():
    # A slow lilt in D major pentatonic for the pelagic run. A drone and one
    # breaker per bar hold the water under a flute that keeps returning to the
    # same three notes, so the loop can turn without a seam.
    score = Score(.86, 32)
    roots = [50, 55, 50, 57, 50, 55, 57, 50]
    melody = [[69, 71, 74], [71, 69, 66], [64, 66, 69], [71, 74, 76],
              [74, 71, 69], [66, 64, 62], [64, 66, 69], [74, 71, 69]]
    for bar, (root, phrase) in enumerate(zip(roots, melody)):
        at = 4 * bar
        score.note(at - 1.2, root - 12, 6.0, air, .30)
        score.note(at - .5, 27, 4.4, surf, .13)
        for off, interval in ((0, 0), (1.5, 7), (2.5, 12)):
            score.note(at + off, root + interval, 1.4, drop, .13)
        for i, pitch in enumerate(phrase):
            score.note(at + .4 + i * .95, pitch, 1.5, flute, .46)
        if bar in (3, 7):
            score.note(at + 3.2, 88, .40, birdcall, .075)
            score.note(at + 3.7, 91, .34, birdcall, .06)
    score.note(30.4, 62, 3.0, bell, .22)
    return score


def main():''')

patch("scripts/compose_region_music.py",
      "    for filename, compose in zip(TRACKS[1:], (lake_reeds, mountain_echo, snow_bells,\n                                              homeward)):",
      "    for filename, compose in zip(TRACKS[1:], (lake_reeds, mountain_echo, snow_bells,\n                                              homeward, seawatch)):")

# ---------------------------------------------------------------- B: kernel mix
patch("src/kernel/main.c",
      "            unsigned main=(phase==0u||phase==17u)?0u:(map>=REGION_COUNT?4u:(1u+map/3u));",
      "            /* The deck, the wharf page and the watch share track 5. */\n"
      "            unsigned sea=(map>=REGION_COUNT || phase==14u)?1u:0u;\n"
      "            unsigned main=(phase==0u||phase==17u)?0u:(sea?5u:(1u+map/3u));")

# ---------------------------------------------------------------- C: no scope key
patch("src/game/campaign.h",
      "    if (keys & KEY_SELECT) { g->scope ^= 1u; g->sea_pan=sea_clamp_pan(g,g->sea_pan); return 1; }\n", "")

patch("src/game/campaign.h",
      "/* Seawatch input: Z marks the nearest bird in the scope window, Tab flips\n"
      "   between the wide binocular and the zoomed monocular, X ends the session. */",
      "/* Seawatch input: Z marks the nearest bird in the binocular window, the\n"
      "   arrows slide the glass along the horizon, X ends the session. */")

# ---------------------------------------------------------------- D: sea HUD
patch("src/game/seawatch_art.h",
      '    text(52,151,game_state.scope?"MONOCULAR":"BINOCULAR",GOLD,1);\n'
      '    text(118,151,"TAB SCOPE",PAPER,1);',
      '    text(52,151,"BINOCULAR",GOLD,1);\n'
      '    text(110,151,GLYPH_LR " PAN",PAPER,1);')

# ---------------------------------------------------------------- E: map sprite
patch("src/game/overworld_art.h",
      "static void map_mark(int x,int y,int available,int cleared) {",
      '''/* OLD FEN on the deck: the same oilskin sou'wester, salt moustache and pipe
   his portrait wears, so the pier and the talk panel never disagree. */
static void map_boatman(int x,int y) {
    static const char *const body[]={
        "000033333000","000333333300","003333333330","001111111100",
        "012222222210","012211221210","012222222210","001444444100",
        "000144444100","001566666510","001566665510","001566665410",
        "000155555100","000017771000","000017071000","000011011000"};
    Color pal[8]={0,RGB(4,8,9),RGB(24,19,14),RGB(9,14,19),RGB(24,25,24),
                  RGB(10,15,20),RGB(15,21,26),RGB(9,13,15)};
    map_sprite(x-6,y-15,body,16,pal,1,0);
}
static void map_mark(int x,int y,int available,int cleared) {''')

patch("src/game/overworld_art.h",
      "    map_character(x,y,(int)id,0,0);\n"
      "    if(id==SEA_MAP){rect(x+3,y+2,10,2,RGB(11,12,14));rect(x+2,y+4,12,1,RGB(5,7,8));}",
      "    if(id==SEA_MAP) map_boatman(x,y);\n"
      "    else map_character(x,y,(int)id,0,0);")

# ---------------------------------------------------------------- F: dialog panel
patch("src/game/guide_art.h",
      "    /* OPEN SEA's boatman speaks through map_caption's two-line panel; the\n"
      "       eight-step interview belongs to the twelve survey stations only. */\n"
      "    if (game_state.phase==NPC_DIALOG && game_state.map_book==SEA_MAP) return;\n", "")

patch("src/game/guide_art.h",
      "    unsigned step=game_state.guide_step, branch=game_state.branch;\n"
      "    const TrailGuide *guide=&trail_guides[id];\n"
      "    int reward=reward_due(&game_state);",
      "    unsigned step=game_state.guide_step, branch=game_state.branch;\n"
      "    const TrailGuide *guide=&trail_guides[id];\n"
      "    int reward=reward_due(&game_state);\n"
      "    int sea_talk=game_state.map_book==SEA_MAP;")

patch("src/game/guide_art.h",
      '    number(208,70,step+1,INK,1);text(215,70,reward?"/8":(crew_offer_due(&game_state)?"/7":"/6"),INK,1);',
      '    number(208,70,step+1,INK,1);text(215,70,reward?"/8":(!sea_talk && crew_offer_due(&game_state)?"/7":"/6"),INK,1);')

patch("src/game/guide_art.h",
      "    } else if (step==6 && crew_offer_due(&game_state)) {",
      "    } else if (sea_talk && step==6) {\n"
      '        text(50,98,"THE BOAT IS READY",INK,1);\n'
      '        notebook_lines(50,110,30,"A SETS THE SAIL ON THIS RUN. B LEAVES IT FOR ANOTHER NIGHT.",RGB(12,14,12));\n'
      "    } else if (step==6 && crew_offer_due(&game_state)) {")

patch("src/game/guide_art.h",
      '                           :(step==6?"A SIGN UP  B SURVEY ONLY"',
      '                           :(sea_talk&&step==6?"A SET SAIL  B STAY"\n'
      '                             :step==6?"A SIGN UP  B SURVEY ONLY"')

# ---------------------------------------------------------------- G: sea talk
patch("src/game/guide_rules.h",
      "static unsigned wardrobe_turn(unsigned old, unsigned count, int backwards) {",
      '''/* Board the boat: the only way onto the deck from OLD FEN's briefing. */
static void sea_board(volatile GameState *g) {
    g->guide_step=g->reply=g->branch=0;
    g->region=SEA_MAP;
    reset_trip(g);
    start_trip(g);
}

static unsigned wardrobe_turn(unsigned old, unsigned count, int backwards) {''')

patch("src/game/guide_rules.h",
      "        g->phase=g->reward_return?ABOUT:OVERWORLD;\n"
      "        g->reward_return=0;\n"
      "        return 1;",
      "        if (g->reward_return==2u) { /* the bell, then straight onto the deck */\n"
      "            g->reward_return=0;\n"
      "            sea_board(g);\n"
      "            return 1;\n"
      "        }\n"
      "        g->phase=g->reward_return?ABOUT:OVERWORLD;\n"
      "        g->reward_return=0;\n"
      "        return 1;")

patch("src/game/guide_rules.h",
      '''    if (g->map_book==SEA_MAP) {
        /* OLD FEN: one short talk; A boards, B stays on the pier. */
        if (keys&(KEY_LEFT|KEY_RIGHT)) { g->sea_route^=1u; return 1; }
        if (keys&(KEY_A|KEY_START)) { g->region=SEA_MAP; reset_trip(g); start_trip(g); return 1; }
        if (keys&KEY_B) { g->phase=OVERWORLD; return 1; }
        return 0;
    }''',
      '''    if (g->map_book==SEA_MAP) {
        /* OLD FEN gets the same six-page briefing as a station guide: the
           route question picks the water, the last page hands over his bell
           and then the boat. START skips the talk and sets sail at once. */
        if (keys&KEY_B) {
            g->guide_step=g->reply=g->branch=0;
            g->phase=OVERWORLD;
            return 1;
        }
        if (keys&KEY_START) { sea_board(g); return 1; }
        if (keys&KEY_A) {
            if (g->guide_step<6) { g->guide_step++; return 1; }
            if (!g->sea_gift) {
                g->sea_gift=1;
                g->region=REGION_COUNT+1;
                g->focus_ticks=REWARD_TICKS;
                g->reward_return=2;
                g->phase=REWARD_ANIM;
                sound(g,FX_GIFT);
            } else sea_board(g);
            return 1;
        }
        if (g->guide_step==2 && (keys&(KEY_LEFT|KEY_RIGHT|KEY_UP|KEY_DOWN))) {
            g->reply^=1u;
            g->branch=g->reply;
            g->sea_route=g->reply;
            return 1;
        }
        if ((keys&KEY_LEFT) && g->guide_step && g->guide_step!=2) {
            g->guide_step--;
            g->reply=g->branch=0;
            return 1;
        }
        return 0;
    }''')

# ---------------------------------------------------------------- H: tests
patch("tests/campaign_test.h",
      "    /* Scope switches narrow the mark window: wide binocular, zoomed mono. */\n"
      "    rules_input(&g,KEY_SELECT);\n"
      "    CHECK(g.scope==1);\n"
      "    rules_input(&g,KEY_SELECT);\n"
      "    CHECK(g.scope==0);",
      "    /* The scope toggle is gone: the wide binocular is the only glass. */\n"
      "    rules_input(&g,KEY_SELECT);\n"
      "    CHECK(g.scope==0);")

print("all patches applied")
