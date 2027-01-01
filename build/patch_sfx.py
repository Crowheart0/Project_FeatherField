from pathlib import Path

def patch(path, pairs):
    p = Path(path); t = p.read_text(encoding="utf-8")
    for old, new in pairs:
        assert old in t, (path, old[:60])
        t = t.replace(old, new, 1)
    p.write_text(t, encoding="utf-8"); print("patched", path)

# 1. a cue of its own for keepsakes
patch("src/game/field_sound.h", [
    ("    FX_FREE, FX_PEEK, FX_SURF, FX_COUNT",
     "    FX_FREE, FX_PEEK, FX_SURF, FX_GIFT, FX_COUNT"),
])

patch("scripts/field_sounds.py", [
    ('    "SURF": [tone(0,.95,86,62,.20),rustle(.06,.88,520,150,.22),rustle(.34,.56,1150,240,.13)],',
     '    "SURF": [tone(0,.95,86,62,.20),rustle(.06,.88,520,150,.22),rustle(.34,.56,1150,240,.13)],\n'
     '    # The keepsake chime: three glassy notes that ring out, unlike the badge fanfare.\n'
     '    "GIFT": [tone(0,.13,1320,1300,.30),tone(.085,.19,1760,1740,.26),\n'
     '             tone(.19,.34,2640,2600,.17),rustle(.02,.10,5200,2600,.09)],'),
])

# 2. gifts ring the keepsake chime, badges keep the fanfare
patch("src/game/guide_rules.h", [
    ("                g->phase=REWARD_ANIM;\n                sound(g,FX_BADGE);",
     "                g->phase=REWARD_ANIM;\n                sound(g,FX_GIFT);"),
])

patch("src/game/campaign.h", [
    ("                g->about_gift = 1;\n                g->region = REGION_COUNT;\n                g->focus_ticks = REWARD_TICKS;\n                g->reward_return = 1;\n                g->phase = REWARD_ANIM;",
     "                g->about_gift = 1;\n                g->region = REGION_COUNT;\n                g->focus_ticks = REWARD_TICKS;\n                g->reward_return = 1;\n                g->phase = REWARD_ANIM;\n                sound(g,FX_GIFT);"),
    ("            if (map==SEA_MAP && !g->sea_gift) g->sea_gift=1;   /* his brass bell */",
     "            if (map==SEA_MAP && !g->sea_gift) { g->sea_gift=1; sound(g,FX_GIFT); }   /* his brass bell */"),
])

patch("src/game/rules.c", [
    ("    g->badge_banner_ticks=180; /* three seconds, then it drops away on its own */",
     "    g->badge_banner_ticks=180; /* three seconds, then it drops away on its own */\n"
     "    g->sound_event=((g->sound_event+256u)&~255u)|FX_BADGE;   /* a distinct fanfare */"),
])

# 3. the pause row counts every slot, not just the twelve provinces
patch("src/game/guide_art.h", [
    ("""            if (i==4) {
                unsigned count=rules_count(game_state.reward_flags&((1u<<REGION_COUNT)-1));
                number(177,y+5,count,active?GOLD:INK,1);
                text(191,y+5,"/12",active?GOLD:INK,1);
            }""",
     """            if (i==4) {
                unsigned count=gift_slot_count(&game_state);
                unsigned slots=REGION_COUNT+2;
                int width=(count<10?6:12)+6+(slots<10?6:12), x=232-width;
                Color ink=active?GOLD:INK;
                number(x,y+5,count,ink,1); x+=count<10?6:12;
                text(x,y+5,"/",ink,1);     x+=6;
                number(x,y+5,slots,ink,1);
            }"""),
])
