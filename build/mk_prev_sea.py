from pathlib import Path

s = Path("src/game/preview.c").read_text(encoding="utf-8")
old = "    redraw();save(dir,\"seawatch-binocular\");"
new = ("    game_state.sea_clock=SEA_EVENT_AT+90;game_state.sea_event=3;\n"
       "    game_state.sea_event_clock=game_state.sea_clock+SEA_EVENT_TICKS-90;\n"
       "    redraw();save(dir,\"seawatch-dinghy\");\n"
       "    game_state.sea_event=4;game_state.sea_clock=SEA_EVENT_AT+90;\n"
       "    game_state.sea_event_clock=game_state.sea_clock+SEA_EVENT_TICKS-90;\n"
       "    redraw();save(dir,\"seawatch-dolphins\");\n"
       + old)
assert old in s
Path("build/prev_sea.c").write_text(s.replace(old, new, 1), encoding="utf-8")
print("preview variant written")
