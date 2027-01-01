from pathlib import Path

src = Path("tests/campaign_test.h")
dst = Path("build/campaign_test.h")
text = src.read_text(encoding="utf-8")
old = "    CHECK(rules_cost(&g)==1);\n    observe(&g,3);\n    CHECK(g.energy==DAY_ENERGY);"
new = (
    '    printf("DBG2 region=%u habitat=%u selection=%u species=%u cost=%u energy=%u\\n",'
    "g.region,g.habitat,g.selection,region_species(g.region,g.habitat*3+g.selection),"
    "rules_cost(&g),g.energy);\n"
) + old
assert old in text, "anchor"
dst.write_text(text.replace(old, new, 1), encoding="utf-8")
print("patched", dst)
