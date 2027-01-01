from pathlib import Path

p = Path("src/kernel/main.c")
t = p.read_text(encoding="utf-8")
old = """        unsigned phase=gba_read(&game,state+offsetof(GameState,phase),4);
        /* The cover and the field note own the title theme; walking onto the
           about page must not hand it a province track. */
        unsigned track=(phase==0u||phase==17u)?0u:(map>=REGION_COUNT?4u:(1u+map/3u));"""
new = """        unsigned phase=gba_read(&game,state+offsetof(GameState,phase),4);
        /* The cover and the field note own the title theme. A keepsake card
           (reward, gifts) must not reselect either: it plays over whatever
           music handed it over, so the cover stays on track 0. */
        if(phase!=18u && phase!=19u) {
            unsigned track=(phase==0u||phase==17u)?0u:(map>=REGION_COUNT?4u:(1u+map/3u));
            audio_select(track);
        }"""
assert old in t
t = t.replace(old, new, 1)
old2 = """        audio_select(track);
        audio_fx(gba_read(&game,state+offsetof(GameState,sound_event),4));"""
new2 = """        audio_fx(gba_read(&game,state+offsetof(GameState,sound_event),4));"""
assert old2 in t
t = t.replace(old2, new2, 1)
p.write_text(t, encoding="utf-8")
print("keepsake cards keep their music")
