from pathlib import Path

p = Path("src/game/overworld_art.h")
t = p.read_text(encoding="utf-8")

anchor = "static void map_portrait(int x,int y,unsigned id) {"
assert anchor in t, "map_portrait anchor"

portrait = r'''/* OLD FEN, the wharf boat: his own face instead of the twelve trail guides'
   shared head. Weathered skin, salt beard, oilskin sou'wester and a pipe on
   calm days, with three expressions the sea dialogue can ask for:
   0 = quiet, 1 = warm, 2 = keen (open water chosen). */
static unsigned boatman_expression(void) {
    if (game_state.phase==NPC_DIALOG && game_state.map_book==SEA_MAP)
        return game_state.sea_route?2u:1u;
    return 0u;
}
static void boatman_portrait(int x,int y,unsigned expr) {
    Color skin=RGB(24,19,14),shade=RGB(18,13,10),beard=RGB(24,25,24),beard_dark=RGB(15,17,16);
    Color hat=RGB(9,14,19),hat_light=RGB(13,19,24),ink=INK;
    rect(x,y,36,33,hat);
    rect(x+2,y+1,31,31,RGB(23,24,19));
    /* neck and oilskin collar */
    rect(x+14,y+23,8,3,skin);
    rect(x+10,y+25,16,3,hat);rect(x+10,y+25,16,1,hat_light);
    /* head */
    rect(x+10,y+7,16,4,skin);
    rect(x+9,y+10,18,9,skin);
    rect(x+11,y+19,14,3,skin);
    rect(x+9,y+10,2,9,shade);rect(x+25,y+10,2,9,shade);
    rect(x+11,y+21,14,1,shade);
    rect(x+7,y+12,2,4,skin);rect(x+27,y+12,2,4,skin);   /* ears */
    /* weathered creases */
    line(x+12,y+9,x+22,y+9,shade);
    line(x+11,y+11,x+15,y+11,beard_dark);line(x+19,y+11,x+23,y+11,beard_dark);
    pixel(x+26,y+13,shade);pixel(x+8,y+13,shade);
    /* nose */
    rect(x+17,y+13,2,4,shade);rect(x+16,y+16,4,1,ink);
    /* salt moustache and chin beard */
    rect(x+13,y+17,10,2,beard);
    rect(x+11,y+20,14,3,beard);
    rect(x+12,y+21,3,1,beard_dark);rect(x+21,y+21,3,1,beard_dark);
    rect(x+8,y+16,2,6,beard);rect(x+26,y+16,2,6,beard);
    /* eyes and mouth per expression */
    if (expr==1) {                      /* warm: raised brows, crinkled eyes */
        rect(x+11,y+12,4,1,beard_dark);pixel(x+10,y+11,beard_dark);
        rect(x+21,y+12,4,1,beard_dark);pixel(x+25,y+11,beard_dark);
        rect(x+12,y+14,3,1,ink);pixel(x+12,y+13,ink);pixel(x+14,y+13,ink);
        rect(x+21,y+14,3,1,ink);pixel(x+21,y+13,ink);pixel(x+23,y+13,ink);
        pixel(x+9,y+15,shade);pixel(x+26,y+15,shade);
        rect(x+14,y+19,9,1,ink);pixel(x+13,y+18,ink);pixel(x+23,y+18,ink);
    } else if (expr==2) {               /* keen: lowered brows, narrowed eyes */
        line(x+11,y+13,x+15,y+11,beard_dark);
        line(x+21,y+11,x+25,y+13,beard_dark);
        rect(x+12,y+14,3,1,ink);rect(x+21,y+14,3,1,ink);
        rect(x+15,y+19,7,1,ink);pixel(x+22,y+18,ink);
        rect(x+23,y+19,4,1,ink);rect(x+26,y+17,2,3,ink);   /* pipe */
    } else {                            /* quiet */
        rect(x+12,y+13,3,2,ink);rect(x+21,y+13,3,2,ink);
        pixel(x+12,y+13,beard);pixel(x+21,y+13,beard);
        rect(x+15,y+19,7,1,ink);
        rect(x+23,y+19,4,1,ink);rect(x+26,y+17,2,3,ink);   /* pipe */
    }
    /* oilskin sou'wester */
    rect(x+8,y+1,20,4,hat);
    rect(x+3,y+4,30,2,hat);
    rect(x+9,y+3,18,1,hat_light);
    rect(x+3,y+6,6,2,hat);
    rect(x+26,y+6,6,2,hat);
}

'''
t = t.replace(anchor, portrait + anchor, 1)

old = '''    const TrailGuide *guide=&trail_guides[id];
    Color color[]={0,RGB(5,8,9),guide->hair,guide->trim,RGB(29,22,16),RGB(21,14,11),guide->trim};'''
new = '''    if(id==SEA_MAP) { boatman_portrait(x,y,boatman_expression()); return; }
    const TrailGuide *guide=&trail_guides[id];
    Color color[]={0,RGB(5,8,9),guide->hair,guide->trim,RGB(29,22,16),RGB(21,14,11),guide->trim};'''
assert old in t, "map_portrait body"
t = t.replace(old, new, 1)

p.write_text(t, encoding="utf-8")
print("portrait installed")
