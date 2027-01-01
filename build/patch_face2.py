from pathlib import Path
import re

src = Path("src/game/overworld_art.h")
t = src.read_text(encoding="utf-8")

start_marker = "/* OLD FEN, the wharf boat:"
end_marker = "static void map_portrait(int x,int y,unsigned id) {"
i = t.index(start_marker)
j = t.index(end_marker, i)

gen = Path("build/faces_gen.txt").read_text(encoding="utf-8").strip().split("\n\n")
assert len(gen) == 3, gen

def rows(block):
    lines = [l.rstrip() for l in block.splitlines() if l.strip().startswith('"')]
    assert len(lines) == 16, len(lines)
    return "\n".join("        " + l.strip() for l in lines)

new = '''/* OLD FEN, the wharf boat: his own face instead of the twelve trail guides'
   shared head. Oilskin sou'wester, salt moustache and a pipe on calm days.
   Three expressions follow the sea dialogue: quiet, warm, keen. */
static unsigned boatman_expression(void) {
    if (game_state.phase==NPC_DIALOG && game_state.map_book==SEA_MAP)
        return game_state.sea_route?2u:1u;
    return 0u;
}
static void boatman_portrait(int x,int y,unsigned expr) {
    static const char *const quiet[]={
%s};
    static const char *const warm[]={
%s};
    static const char *const keen[]={
%s};
    Color color[]={0,RGB(5,8,9),RGB(24,19,14),RGB(18,13,10),RGB(24,25,24),RGB(15,17,16),RGB(9,14,19)};
    rect(x,y,36,33,RGB(9,14,19));
    rect(x+2,y+1,31,31,RGB(23,24,19));
    map_sprite(x+3,y+1,expr==1?warm:(expr==2?keen:quiet),16,color,2,0);
}

''' % (rows(gen[0]), rows(gen[1]), rows(gen[2]))

t = t[:i] + new + t[j:]
src.write_text(t, encoding="utf-8")
print("grid portrait installed")
