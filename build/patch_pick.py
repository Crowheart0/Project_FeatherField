from pathlib import Path

p = Path("src/game/overworld_art.h")
t = p.read_text(encoding="utf-8")

t = t.replace('"WHICH WATER TONIGHT BIRDER?","LEFT-RIGHT PICKS THE RUN."',
              '"WHICH WATER TONIGHT BIRDER","LEFT-RIGHT PICKS THE RUN."', 1)
t = t.replace('if(id==SEA_MAP) text(47,143,game_state.sea_route?"OPEN WATER":"INNER CHANNEL",GOLD,1);',
              'if(id==SEA_MAP) text(47,140,game_state.sea_route?"OPEN WATER":"INNER CHANNEL",GOLD,1);', 1)
p.write_text(t, encoding="utf-8")
print("line1 + pick y fixed")
