from pathlib import Path

def patch(path, old, new, count=1):
    p = Path(path)
    t = p.read_text(encoding="utf-8")
    assert old in t, f"anchor missing in {path}: {old[:60]}"
    p.write_text(t.replace(old, new, count), encoding="utf-8")

# 1) sleeping bird: squash without skipping rows, so no hollow stripes.
patch("src/game/game.c",
      "        else if(action==2) py=14+(y*3)/2+(int)((beat>>1)&1u);",
      "        else if(action==2) py=4+(y*2)/3+lift+(int)((beat>>1)&1u); /* doze: squashed, every row drawn */")

# 2) badge banner: yellow strip with dark ink.
patch("src/game/game.c",
      '''    rect(0,16,240,13,INK);
    rect(0,28,240,1,GOLD);
    text(7,19,"NEW BADGE",GOLD,1);
    text(66,19,campaign_badge_name(game_state.badge_banner_id),WHITE,1);''',
      '''    rect(0,16,240,13,GOLD);
    rect(0,28,240,1,INK);
    text(7,19,"NEW BADGE",INK,1);
    text(66,19,campaign_badge_name(game_state.badge_banner_id),INK,1);''')

# 3) pause menu: eight rows, audio switches, keepsake counter inside the bar.
patch("src/game/guide_art.h",
      '''    static const char *const rows_main[]={"RESUME","SAVE GAME","LOAD GAME","OUTFIT","KEEPSAKES","QUIT TO TITLE"};''',
      '''    static const char *const rows_main[]={"RESUME","SAVE GAME","LOAD GAME","OUTFIT","KEEPSAKES","MUSIC","SOUND","QUIT TO TITLE"};''')

patch("src/game/guide_art.h",
      '''    unsigned rows=shown==0?6:SAVE_SLOTS;
    for (unsigned i=0;i<rows;i++) {
        int y=26+(int)i*20;''',
      '''    unsigned rows=shown==0?8:SAVE_SLOTS;
    for (unsigned i=0;i<rows;i++) {
        int y=26+(int)i*14;''')

patch("src/game/guide_art.h",
      '''        rect(12,y,216,18,active?RGB(8,17,16):RGB(26,26,21));''',
      '''        rect(12,y,216,13,active?RGB(8,17,16):RGB(26,26,21));''')

patch("src/game/guide_art.h",
      '''            text(22,y+5,rows_main[i],active?WHITE:INK,1);
            if (i==4) {
                unsigned count=gift_slot_count(&game_state);
                unsigned slots=REGION_COUNT+2;
                int width=(count<10?6:12)+6+(slots<10?6:12), x=232-width;''',
      '''            text(22,y+3,rows_main[i],active?WHITE:INK,1);
            if (i>=5 && i<=6) {
                Color ink=active?WHITE:INK;
                int on=!(game_state.audio_off&(i==5?1u:2u));
                text(190,y+3,on?"ON":"OFF",on?GREEN:MUTED,1);
            }
            if (i==4) {
                unsigned count=gift_slot_count(&game_state);
                unsigned slots=REGION_COUNT+2;
                int width=(count<10?6:12)+6+(slots<10?6:12), x=226-width;''')

patch("src/game/guide_art.h",
      '''        if (active) { rect(12,y,3,18,GOLD); }''',
      '''        if (active) { rect(12,y,3,13,GOLD); }''')

# 4) pause input: eight rows, music/effects switches.
patch("src/game/guide_rules.h",
      '''    unsigned rows=screen==0?6:SAVE_SLOTS;''',
      '''    unsigned rows=screen==0?8:SAVE_SLOTS;''')

patch("src/game/guide_rules.h",
      '''            else if (g->menu_row==4) { open_gifts(g,0); return 1; }
            else { g->menu_screen=3; g->save_request=(3u<<8); } /* quit resets the ROM */''',
      '''            else if (g->menu_row==4) { open_gifts(g,0); return 1; }
            else if (g->menu_row==5) { g->audio_off^=1u; }        /* music */
            else if (g->menu_row==6) { g->audio_off^=2u; }        /* effects */
            else { g->menu_screen=3; g->save_request=(3u<<8); } /* quit resets the ROM */''')

# 5) GameState: audio switch bits.
patch("src/game/rules.h",
      "    uint32_t idle_ticks, sound_event;",
      "    uint32_t idle_ticks, sound_event;\n    uint32_t audio_off; /* bit0 music muted, bit1 effects muted */")

# 6) kernel: right track per region, robust loop, and audio switch sync.
patch("src/kernel/main.c",
      '''static void sync_map_music(void) {
    const unsigned state=0x02000000u;
    if(gba_read(&game,state,4)==0x46454154u) {
        unsigned map=gba_read(&game,state+offsetof(GameState,region),4);
        unsigned bonus=gba_read(&game,state+offsetof(GameState,bonus_track),4);
        audio_select((bonus&(1u<<map))?4u:map/3);
        audio_fx(gba_read(&game,state+offsetof(GameState,sound_event),4));
    }
}''',
      '''static unsigned audio_off_seen;
static void sync_audio_switches(void) {
    const unsigned state=0x02000000u;
    if(gba_read(&game,state,4)!=0x46454154u) return;
    unsigned off=gba_read(&game,state+offsetof(GameState,audio_off),4);
    unsigned diff=off^audio_off_seen;
    if(diff&1u) audio_toggle();
    if(diff&2u) audio_fx_toggle();
    audio_off_seen=off;
}
static void sync_map_music(void) {
    const unsigned state=0x02000000u;
    if(gba_read(&game,state,4)==0x46454154u) {
        unsigned map=gba_read(&game,state+offsetof(GameState,region),4);
        unsigned bonus=gba_read(&game,state+offsetof(GameState,bonus_track),4);
        /* Track 0 is the title theme, so region tracks start at 1. The sea and
           bonus maps share the last track instead of wrapping onto the title. */
        unsigned track=map>=REGION_COUNT?4u:(1u+map/3u);
        if(map<REGION_COUNT && (bonus&(1u<<map))) track=4u;
        audio_select(track);
        audio_fx(gba_read(&game,state+offsetof(GameState,sound_event),4));
    }
    sync_audio_switches();
}''')

# 7) drivers: effects independent of music, and a robust track wrap.
patch("src/kernel/drivers.c",
      "    if(!id || id>=FX_COUNT || !effects_enabled || !playing) return;",
      "    if(!id || id>=FX_COUNT || !effects_enabled) return;")

patch("src/kernel/drivers.c",
      '''            position+=2;
            if(position==bytes) position=0;''',
      '''            position+=2;
            if(position>=bytes) position=0;''')

print("all patches applied")
