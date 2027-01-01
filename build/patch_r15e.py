from pathlib import Path

p = Path("src/game/guide_art.h")
t = p.read_text(encoding="utf-8")

old = '''    rect(12,124,216,18,INK);
    if (count>=SEA_CREW) text(24,129,"A SET SAIL - THE CREW IS COMPLETE",GOLD,1);
    else if (game_state.assist) text(24,129,"A SET SAIL - NO CREW NEEDED",GOLD,1);
    else text(24,129,"NEED FOUR BIRDERS TO SET SAIL",PAPER,1);'''

new = '''    rect(12,124,216,18,INK);
    if (count>=SEA_CREW) {
        text(24,129,"OLD FEN: \\"THE TIDE IS WITH YOU.\\"",GOLD,1);
        text(24,136,"A SET SAIL",PAPER,1);
    } else if (game_state.assist)
        text(24,129,"A SET SAIL - NO CREW NEEDED",GOLD,1);
    else text(24,129,"NEED FOUR BIRDERS TO SET SAIL",PAPER,1);'''

assert old in t
p.write_text(t.replace(old, new, 1), encoding="utf-8")
print("boatman speaks (clean)")
