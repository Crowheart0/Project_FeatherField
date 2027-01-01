from pathlib import Path
root = Path(__file__).resolve().parent.parent
def edit(rel, old, new):
    p = root/rel
    t = p.read_text(encoding='utf-8')
    assert old in t, (rel, old[:80])
    p.write_text(t.replace(old, new, 1), encoding='utf-8')

edit('tests/game_extensions_test.c',
"""static int atlas_words(void) {
    GameState g;
    for (unsigned n=0;n<9;n++) {
        rules_init(&g);
        unsigned id=expected[12][n];
        g.region_seen[SEA_MAP]=BIT(n);
        REQUIRE(rules_atlas_count(&g)==(id>=32));
        if (id<32) g.atlas_seen=BIT(id);
        for (unsigned i=0;i<39;i++) REQUIRE(!!rules_atlas_has(&g,i)==(i==id));
        REQUIRE(rules_atlas_count(&g)==1);
    }
    rules_init(&g);
    g.region_seen[0]=511;
    return !rules_atlas_count(&g);
}""",
"""static int atlas_words(void) {
    GameState g;
    for (unsigned n=0;n<9;n++) {
        rules_init(&g);
        unsigned id=expected[12][n];
        /* A bare province record no longer gilds an atlas entry. */
        g.region_seen[SEA_MAP]=BIT(n);
        REQUIRE(rules_atlas_count(&g)==0);
        if (id<32) g.atlas_seen=BIT(id); else g.atlas_high=BIT(id-32);
        for (unsigned i=0;i<39;i++) REQUIRE(!!rules_atlas_has(&g,i)==(i==id));
        REQUIRE(rules_atlas_count(&g)==1);
    }
    rules_init(&g);
    g.region_seen[0]=511;
    return !rules_atlas_count(&g);
}""")

edit('tests/state_edges.c',
"""    unsigned phases[]={FRAMING,FOCUS,HAPPY};
    int ok=1;
    for(unsigned i=0;i<3;i++) {""",
"""    /* HAPPY deliberately treats START as "walk again"; the frozen phases
       ignore it and must keep every counter untouched. */
    unsigned phases[]={FRAMING,FOCUS};
    int ok=1;
    for(unsigned i=0;i<2;i++) {""")
print('tests updated')
