"""Round 32: map ENTER opens the handbook (tutorial) when nothing else is in reach."""
from pathlib import Path

c = Path("src/game/campaign.h")
t = c.read_text(encoding="utf-8")

old = """            g->phase=PLAY;
            /* Re-evaluate the species on returning to this perch after
               another walk: the recorded trip, energy and score persist. */
            return 1;
        }
        return 0;
    }"""
new = """            g->phase=PLAY;
            /* Re-evaluate the species on returning to this perch after
               another walk: the recorded trip, energy and score persist. */
            return 1;
        }
        /* Nothing in reach: Enter opens the birder's handbook, which has its
           own exit key (B or Enter on the first page). */
        g->tutorial_page = 0;
        g->phase = TUTORIAL;
        return 1;
    }"""
assert old in t
c.write_text(t.replace(old, new, 1), encoding="utf-8")

# HUD hint: Enter now opens the handbook, Start still opens the badges page.
h = Path("src/game/overworld_art.h")
ht = h.read_text(encoding="utf-8")
if "ENTER/START BADGES" in ht:
    ht = ht.replace("ENTER/START BADGES", "ENTER GUIDE  START BADGES", 1)
    h.write_text(ht, encoding="utf-8")
    print("hud hint updated")
print("map enter -> tutorial")
