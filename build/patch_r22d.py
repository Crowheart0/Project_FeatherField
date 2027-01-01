from pathlib import Path

def patch(path, pairs):
    p = Path(path)
    t = p.read_text(encoding="utf-8")
    for old, new in pairs:
        assert old in t, (path, old[:70])
        t = t.replace(old, new, 1)
    p.write_text(t, encoding="utf-8")

# kernel: the cover and the field note keep the title theme
patch("src/kernel/main.c", [(
"""        unsigned track=map>=REGION_COUNT?4u:(1u+map/3u);""",
"""        unsigned phase=gba_read(&game,state+offsetof(GameState,phase),4);
        /* The cover and the field note own the title theme; walking onto the
           about page must not hand it a province track. */
        unsigned track=(phase==0u||phase==17u)?0u:(map>=REGION_COUNT?4u:(1u+map/3u));""")])

# game: a keepsake handover queues its own chime; do not overwrite it
patch("src/game/rules.c", [(
"""    if(!handle_input(g,keys)) return 0;
    unsigned cue=FX_PAGE;""",
"""    if(!handle_input(g,keys)) return 0;
    /* Handlers that hand over a keepsake queue their own chime; the generic
       per-input page rustle would replace it in the same tick. */
    if(g->phase==REWARD_ANIM) return 1;
    unsigned cue=FX_PAGE;""")])
print("kernel music + gift chime patched")
