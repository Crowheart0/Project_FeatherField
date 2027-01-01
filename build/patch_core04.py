from pathlib import Path

p = Path("tests/core_test.c")
t = p.read_text(encoding="utf-8")
old = """    Gba fake; gba_init(&fake,code,sizeof code);
    *(uint32_t *)(fake.ewram+offsetof(GameState,score))=0xffff;
    *(uint32_t *)(fake.ewram+offsetof(GameState,day))=31;
    *(uint32_t *)(fake.ewram+offsetof(GameState,region))=300;
    *(uint32_t *)(fake.ewram+offsetof(GameState,seen))=5;
    save_slot_write(2,&fake);"""
new = """    /* Reuse the static model: a local Gba would need ~420 KiB of stack. */
    reset();
    *(uint32_t *)(t.ewram+offsetof(GameState,score))=0xffff;
    *(uint32_t *)(t.ewram+offsetof(GameState,day))=31;
    *(uint32_t *)(t.ewram+offsetof(GameState,region))=300;
    *(uint32_t *)(t.ewram+offsetof(GameState,seen))=5;
    save_slot_write(2,&t);"""
assert old in t
p.write_text(t.replace(old, new, 1), encoding="utf-8")
print("SAVE-06 uses the static model (no 420 KiB stack frame)")
