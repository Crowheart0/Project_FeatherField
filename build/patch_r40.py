from pathlib import Path

root = Path(__file__).resolve().parent.parent
def edit(rel, old, new, count=1):
    p = root/rel
    t = p.read_text(encoding='utf-8')
    assert t.count(old) >= count, (rel, old[:70], t.count(old))
    p.write_text(t.replace(old, new, count), encoding='utf-8')

# --- rules.h: append sound queue and high atlas word ---
edit('src/game/rules.h',
     "    uint32_t host_clock; /* kernel monotonic 60 Hz time; zero on native GBA */\n} GameState;",
     "    uint32_t host_clock; /* kernel monotonic 60 Hz time; zero on native GBA */\n"
     "    /* Sound events queued during one game frame; the kernel drains them\n"
     "       in order, so two cues in the same frame are not lost. */\n"
     "    uint32_t sound_queue[4];\n"
     "    /* Atlas bits for species 32..38 (species<32 stay in atlas_seen). */\n"
     "    uint32_t atlas_high;\n} GameState;")

# --- rules.c: unified atlas and queued sound ---
edit('src/game/rules.c',
"""int rules_atlas_has(const volatile GameState *g,unsigned species) {
    if(species>=SPECIES_COUNT) return 0;
    if(species<32)return (g->atlas_seen&(1u<<species))!=0;
    for(unsigned map=0;map<=SEA_MAP;map++) {
        uint32_t bits=g->region_seen[map];
        for(unsigned slot=0;slot<9;slot++) if((bits&(1u<<slot)) && region_species(map,slot)==species) return 1;
    }
    return 0;
}""",
"""int rules_atlas_has(const volatile GameState *g,unsigned species) {
    if(species>=SPECIES_COUNT) return 0;
    if(species<32)return (g->atlas_seen&(1u<<species))!=0;
    return (g->atlas_high&(1u<<(species-32)))!=0;
}""")

edit('src/game/rules.c',
"""static void sound(volatile GameState *g, unsigned cue) {
    g->sound_event=((g->sound_event+256u)&~255u)|cue;
}""",
"""static void sound(volatile GameState *g, unsigned cue) {
    g->sound_event=((g->sound_event+256u)&~255u)|cue;
    for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
}""")

edit('src/game/rules.c',
     "    g->sound_event=((g->sound_event+256u)&~255u)|FX_BADGE;   /* a distinct fanfare */\n",
     "    sound(g,FX_BADGE);                                      /* a distinct fanfare */\n")

edit('src/game/rules.c',
"    if(species<32)g->atlas_seen|=1u<<species;\n    g->observations++;\n    g->score+=2+(first?6:0)+(g->sea_route==0?1u:0u);   /* calm water, tidy notes */\n    g->sound_event=((g->sound_event+256u)&~255u)|(first?FX_GOLD:FX_SHUTTER);",
"    if(species<32)g->atlas_seen|=1u<<species;\n    else g->atlas_high|=1u<<(species-32);\n    g->observations++;\n    g->score+=2+(first?6:0)+(g->sea_route==0?1u:0u);   /* calm water, tidy notes */\n    sound(g,first?FX_GOLD:FX_SHUTTER);")

# --- campaign.h ---
edit('src/game/campaign.h',
     "    g->atlas_seen = g->atlas_page = g->cleared_mask = 0;",
     "    g->atlas_seen = g->atlas_high = g->atlas_page = g->cleared_mask = 0;\n"
     "    for (unsigned i=0;i<4;i++) g->sound_queue[i]=0;")
edit('src/game/campaign.h',
     "    if(species<32) g->atlas_seen |= 1u << species;",
     "    if(species<32) g->atlas_seen |= 1u << species;\n    else g->atlas_high |= 1u << (species-32);")
edit('src/game/campaign.h',
     "            g->sound_event=((g->sound_event+256u)&~255u)|FX_FREE;",
     "            sound(g,FX_FREE);")

# --- preview journal all-species seed ---
edit('src/game/preview.c',
     "    game_state.atlas_seen=((1u<<30)-1)|SEA_BIRD_MASK;game_state.phase=JOURNAL;",
     "    game_state.atlas_seen=((1u<<30)-1)|(3u<<30);game_state.atlas_high=0x7fu;game_state.phase=JOURNAL;")

# --- qemu_session state names ---
edit('scripts/qemu_session.py',
     "               'render_busy','render_seq','host_clock']",
     "               'render_busy','render_seq','host_clock',\n"
     "               'sound_queue_0','sound_queue_1','sound_queue_2','sound_queue_3','atlas_high']")

# --- guide_rules: keep cursor on MUSIC/SOUND toggles ---
edit('src/game/guide_rules.h',
"""        else if (screen==1) { g->menu_screen=3; g->save_request=(1u<<8)|g->menu_row; }
        else if (screen==2) { g->menu_screen=4; g->save_request=(2u<<8)|g->menu_row; }
        g->menu_row=0;
        return 1;""",
"""        else if (screen==1) { g->menu_screen=3; g->save_request=(1u<<8)|g->menu_row; }
        else if (screen==2) { g->menu_screen=4; g->save_request=(2u<<8)|g->menu_row; }
        /* Toggling MUSIC or SOUND stays on that row so the A press can be
           repeated without climbing back down the list. */
        if (!(screen==0 && (g->menu_row==5 || g->menu_row==6))) g->menu_row=0;
        return 1;""")

# --- drivers.c: 8-bit music + queued effects ---
edit('src/kernel/drivers.c',
"""    position=0;
    switches++;
}
static int sample_at(unsigned offset) {
    const unsigned char *p=_binary_build_music_pcm_start+offset;
    return (int16_t)(p[0]|((unsigned)p[1]<<8));
}
extern const int16_t _binary_build_effects_pcm_start[];
static unsigned fx_seen,fx_count,fx_pos[2],fx_end[2],fx_voice;
static int effects_enabled=1;
unsigned audio_fx_count(void) { return fx_count; }
void audio_fx_reset(unsigned event) { fx_seen=event; fx_end[0]=fx_end[1]=0; }
void audio_fx_toggle(void) { effects_enabled=!effects_enabled; fx_end[0]=fx_end[1]=0; }
void audio_fx(unsigned event) {
    if(event==fx_seen) return;
    fx_seen=event;
    unsigned id=event&255;
    if(!id || id>=FX_COUNT || !effects_enabled) return;
    fx_voice^=1;
    fx_pos[fx_voice]=fx_offsets[id];
    fx_end[fx_voice]=fx_offsets[id+1];
    fx_count++;
}""",
"""    position=0;
    switches++;
}
static int sample_at(unsigned offset) {
    /* Music PCM is signed 8-bit mono; one byte per 22050 Hz frame. */
    const signed char *p=(const signed char *)_binary_build_music_pcm_start+offset;
    return (int)p[0]<<8;
}
extern const int16_t _binary_build_effects_pcm_start[];
static unsigned fx_seen,fx_count,fx_pos[2],fx_end[2],fx_voice;
static unsigned fx_queue[8],fx_queue_len;
static int effects_enabled=1;
unsigned audio_fx_count(void) { return fx_count; }
void audio_fx_reset(unsigned event) {
    fx_seen=event; fx_end[0]=fx_end[1]=0; fx_queue_len=0;
}
void audio_fx_toggle(void) {
    effects_enabled=!effects_enabled; fx_end[0]=fx_end[1]=0;
    if(!effects_enabled) fx_queue_len=0;
}
static unsigned fx_priority(unsigned id) {
    /* A gift or a new badge outranks incidental clicks when the queue is
       crowded; ties are served oldest first. */
    return (id==FX_GIFT || id==FX_BADGE) ? 2u : 1u;
}
void audio_fx(unsigned event) {
    if(event==fx_seen) return;
    fx_seen=event;
    unsigned id=event&255;
    if(!id || id>=FX_COUNT || !effects_enabled) return;
    fx_count++;
    if(fx_queue_len<8) { fx_queue[fx_queue_len++]=id; return; }
    /* Queue full: replace the least valuable queued cue if this one beats it. */
    unsigned worst=0,worst_score=fx_priority(fx_queue[0]);
    for(unsigned i=1;i<fx_queue_len;i++) {
        unsigned score=fx_priority(fx_queue[i]);
        if(score<worst_score) { worst=i; worst_score=score; }
    }
    if(fx_priority(id)>worst_score) fx_queue[worst]=id;
}
static void fx_fill_voices(void) {
    for(unsigned v=0;v<2 && fx_queue_len;v++) {
        if(fx_pos[v]<fx_end[v]) continue;
        unsigned pick=0,best=fx_priority(fx_queue[0]);
        for(unsigned i=1;i<fx_queue_len;i++) {
            unsigned score=fx_priority(fx_queue[i]);
            if(score>best) { best=score; pick=i; }
        }
        unsigned id=fx_queue[pick];
        for(unsigned i=pick+1;i<fx_queue_len;i++) fx_queue[i-1]=fx_queue[i];
        fx_queue_len--;
        fx_voice=v;
        fx_pos[v]=fx_offsets[id];
        fx_end[v]=fx_offsets[id+1];
    }
}""")

edit('src/kernel/drivers.c',
"""    for(unsigned i=0;i<512 && !(MMIO(AUDIO+8)&32);i++) {
        int sample=0;
        if(playing) {
            sample=sample_at(start+position);
            if(blend_left) {
                int weight=(int)blend_left;
                sample=(sample_at(previous_position)*weight+sample*(BLEND_FRAMES-weight))/BLEND_FRAMES;
                previous_position+=2;
                if(previous_position==previous_end) previous_position=previous_start;
                blend_left--;
            }
            position+=2;
            if(position>=bytes) position=0;
        }""",
"""    fx_fill_voices();
    for(unsigned i=0;i<512 && !(MMIO(AUDIO+8)&32);i++) {
        int sample=0;
        if(playing) {
            sample=sample_at(start+position);
            if(blend_left) {
                int weight=(int)blend_left;
                sample=(sample_at(previous_position)*weight+sample*(BLEND_FRAMES-weight))/BLEND_FRAMES;
                previous_position+=1;
                if(previous_position>=previous_end) previous_position=previous_start;
                blend_left--;
            }
            position+=1;
            if(position>=bytes) position=0;
        }""")
edit('src/kernel/drivers.c',
     "unsigned audio_track_position(void) {return position/2;}",
     "unsigned audio_track_position(void) {return position;}")
edit('src/kernel/drivers.c',
"""        for(unsigned v=0;v<2;v++)
            if(fx_pos[v]<fx_end[v]) sample+=_binary_build_effects_pcm_start[fx_pos[v]++];""",
"""        for(unsigned v=0;v<2;v++)
            if(fx_pos[v]<fx_end[v]) sample+=_binary_build_effects_pcm_start[fx_pos[v]++];
        if((i&63)==0) fx_fill_voices();""")

# --- main.c: cache music selection, drain sound queue, HUD on demand ---
edit('src/kernel/main.c',
"""static void sync_map_music(void) {
    const unsigned state=0x02000000u;
    if(gba_read(&game,state,4)==0x46454154u) {
        unsigned map=gba_read(&game,state+offsetof(GameState,region),4);
        unsigned bonus=gba_read(&game,state+offsetof(GameState,bonus_track),4);
        /* Track 0 is the title theme, so region tracks start at 1. The sea and
           bonus maps share the last track instead of wrapping onto the title. */
        unsigned phase=gba_read(&game,state+offsetof(GameState,phase),4);
        /* The cover and the field note own the title theme. A keepsake card
           (reward, gifts) must not reselect either: it plays over whatever
           music handed it over, so the cover stays on track 0. */
        if(phase!=18u && phase!=19u) {
            /* The deck, the wharf page and the watch share track 5. */
            unsigned sea=(map>=REGION_COUNT || phase==14u)?1u:0u;
            unsigned main=(phase==0u||phase==17u)?0u:(sea?5u:(1u+map/3u));
            if(main && map<REGION_COUNT && (bonus&(1u<<map))) main=4u;
            audio_select(main);
        }
        static unsigned badge_seen,gift_seen;
        unsigned badge=gba_read(&game,state+offsetof(GameState,badge_ping),4);
        unsigned gift=gba_read(&game,state+offsetof(GameState,gift_ping),4);
        if(badge!=badge_seen) { badge_seen=badge; audio_fx(FX_BADGE); }
        if(gift!=gift_seen) { gift_seen=gift; audio_fx(FX_GIFT); }
        audio_fx(gba_read(&game,state+offsetof(GameState,sound_event),4));
    }
    sync_audio_switches();
}""",
"""static unsigned music_map=0xffffffffu,music_bonus,music_phase;
static void drain_sound_queue(void) {
    const unsigned state=0x02000000u;
    for(unsigned i=0;i<4;i++) {
        unsigned offset=state+offsetof(GameState,sound_queue)+i*4;
        unsigned event=gba_read(&game,offset,4);
        if(!event) continue;
        audio_fx(event);
        gba_write(&game,offset,0,4);
    }
}
static void clear_sound_queue(void) {
    const unsigned state=0x02000000u;
    for(unsigned i=0;i<4;i++)
        gba_write(&game,state+offsetof(GameState,sound_queue)+i*4,0,4);
}
static void sync_map_music(void) {
    const unsigned state=0x02000000u;
    if(gba_read(&game,state,4)==0x46454154u) {
        unsigned map=gba_read(&game,state+offsetof(GameState,region),4);
        unsigned bonus=gba_read(&game,state+offsetof(GameState,bonus_track),4);
        /* Track 0 is the title theme, so region tracks start at 1. The sea and
           bonus maps share the last track instead of wrapping onto the title. */
        unsigned phase=gba_read(&game,state+offsetof(GameState,phase),4);
        /* The cover and the field note own the title theme. A keepsake card
           (reward, gifts) must not reselect either: it plays over whatever
           music handed it over, so the cover stays on track 0. */
        if(music_map!=map || music_bonus!=bonus || music_phase!=phase) {
            music_map=map; music_bonus=bonus; music_phase=phase;
            if(phase!=18u && phase!=19u) {
                /* The deck, the wharf page and the watch share track 5. */
                unsigned sea=(map>=REGION_COUNT || phase==14u)?1u:0u;
                unsigned main=(phase==0u||phase==17u)?0u:(sea?5u:(1u+map/3u));
                if(main && map<REGION_COUNT && (bonus&(1u<<map))) main=4u;
                audio_select(main);
            }
        }
        static unsigned badge_seen,gift_seen;
        unsigned badge=gba_read(&game,state+offsetof(GameState,badge_ping),4);
        unsigned gift=gba_read(&game,state+offsetof(GameState,gift_ping),4);
        if(badge!=badge_seen) { badge_seen=badge; audio_fx(FX_BADGE); }
        if(gift!=gift_seen) { gift_seen=gift; audio_fx(FX_GIFT); }
        drain_sound_queue();
    }
    sync_audio_switches();
}""")

edit('src/kernel/main.c',
"""            publish_switches();
            audio_fx_reset(gba_read(&game,state+offsetof(GameState,sound_event),4));
            sync_map_music();
        } else result=1;
    } else if(cmd==3) {gba_init(&game,rom_image,rom_bytes);screen_game_reset();}""",
"""            publish_switches();
            audio_fx_reset(gba_read(&game,state+offsetof(GameState,sound_event),4));
            clear_sound_queue();
            music_map=0xffffffffu;
            sync_map_music();
        } else result=1;
    } else if(cmd==3) {
        gba_init(&game,rom_image,rom_bytes);
        screen_game_reset();
        music_map=0xffffffffu;
    }""")

edit('src/kernel/main.c',
"""                    publish_switches();
                    audio_fx_reset(gba_read(&game,0x02000000u+offsetof(GameState,sound_event),4));
                    sync_map_music();
                }""",
"""                    publish_switches();
                    audio_fx_reset(gba_read(&game,0x02000000u+offsetof(GameState,sound_event),4));
                    clear_sound_queue();
                    music_map=0xffffffffu;
                    sync_map_music();
                }""")

edit('src/kernel/main.c',
     "            if(command=='D') {diagnostic=!diagnostic;uart_puts(\"EVENT MONITOR\\n\");}",
     "            if(command=='D') {diagnostic=!diagnostic;hud();uart_puts(\"EVENT MONITOR\\n\");}")
edit('src/kernel/main.c',
     "        if((unsigned)(clock_us()-last)>=1000000) {last=clock_us();status();hud();}",
     "        if((unsigned)(clock_us()-last)>=1000000) {last=clock_us();status();}")

print('kernel/game/sound/atlas patches applied')
