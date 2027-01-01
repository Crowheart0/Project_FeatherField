from pathlib import Path
s = Path("tests/campaign_test.h").read_text(encoding="utf-8")
mark = "    CHECK(marked && (g.badges&(1u<<17)));"
dbg = ('    printf("DBGS marked=%u badges=%08x sea_seen=%u count=%u day=%u\\n",'
       'marked,g.badges,g.region_seen[SEA_MAP],g.sea_count,g.sea_day);\n') + mark
assert mark in s
s = s.replace(mark, dbg, 1)
Path("build/campaign_test.h").write_text(s, encoding="utf-8")
print("dbg copy written")
