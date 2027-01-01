from pathlib import Path
p = Path('src/game/rules.c')
t = p.read_text(encoding='utf-8')
old = ('            /* The celebration ends at the water: the wharf roster opens with\n'
       '               the boat and the crew ready to be signed. */\n'
       '            g->phase=OVERWORLD;g->notice=MAP_NOTICE_FINISH;')
new = ('            /* The celebration ends at the water: the Liaoning run hands the\n'
       '               walker straight to the Shanghai wharf, so the boat, the\n'
       '               roster and the crew signing are the next thing on screen. */\n'
       '            g->phase=SEA_PORT;g->map_book=0;g->region=0;')
assert old in t, 'finale anchor'
p.write_text(t.replace(old, new, 1), encoding='utf-8')
print('finale -> SEA_PORT restored')
