from pathlib import Path

# 1) The sea-mark assertion must use the renderer's own visibility predicate
#    instead of a hard-coded centred circle: sea_geometry.h moved the glass to
#    x=50..238 with pan/zoom projection, so the test and the renderer drifted.
t = Path('tests/campaign_test.h')
s = t.read_text(encoding='utf-8')

anchor_inc = '#include "../src/game/reward.h"\n'
assert anchor_inc in s, 'include anchor'
if 'sea_geometry.h' not in s:
    s = s.replace(anchor_inc, anchor_inc + '#include "../src/game/sea_geometry.h"\n', 1)

old_loop = (
    '        int hit=0;\n'
    '        for (unsigned i=0;i<SEA_FLOCK;i++) {\n'
    '            if (g.flock[i].state!=SEA_MARK) continue;\n'
    '            int32_t px=g.flock[i].x>>4, dx=px-SEA_CENTER_X, dy=(int32_t)g.flock[i].y-SEA_CENTER_Y;\n'
    '            if (dx*dx+dy*dy<=SEA_BINOC_R*SEA_BINOC_R) hit=1;\n'
    '        }\n'
)
new_loop = (
    '        /* Ask the renderer whether a coloured wing pixel is actually inside\n'
    '           the glass: same glyph, projection, scale and rim as drawing. */\n'
    '        int hit=0;\n'
    '        for (unsigned i=0;i<SEA_FLOCK;i++) {\n'
    '            if (g.flock[i].state!=SEA_MARK) continue;\n'
    '            if (sea_bird_visible(&g,i)) hit=1;\n'
    '        }\n'
)
assert old_loop in s, 'loop anchor'
s = s.replace(old_loop, new_loop, 1)
t.write_text(s, encoding='utf-8')
print('campaign_test.h: sea mark now uses sea_bird_visible()')
