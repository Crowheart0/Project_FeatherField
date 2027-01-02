/* The cover gift at keepsake scale: the icon at three times, with a wing
   patch, an eye glint, its fire tail streamers and the perch it sits on. */
static void gift_icon(int x,int y,int scale,unsigned id);
static void myzornis_portrait(int x,int y) {
    Color tail=RGB(31,7,5), deep=RGB(17,4,3), olive=RGB(23,27,12);
    Color glint=RGB(30,30,26), wood=RGB(10,7,4);
    gift_icon(x,y,3,REGION_COUNT);
    rect(x+11,y+17,10,5,olive);        /* olive wing panel */
    rect(x+8,y+7,2,2,glint);           /* eye */
    rect(x+30,y+25,6,2,tail);          /* the fire tail */
    rect(x+33,y+28,5,2,tail);
    rect(x+36,y+31,4,3,deep);
    rect(x-5,y+36,46,2,wood);          /* and the branch it sits on */
    rect(x-3,y+33,5,4,wood);
}

/* The guide keepsakes, displayed from the same collection on receipt and
 * later in the case. Each shape is an original 12-pixel enamel-style icon.
 * The last slot is the cover gift: a fire-tailed myzornis. */
static void gift_icon(int x,int y,int scale,unsigned id) {    static const char myzornis[12][13]={
        "000111000000",
        "001222100000",
        "012333210000",
        "012222221000",
        "012222222100",
        "001222222100",
        "000122222100",
        "000012222100",
        "000001222140",
        "000000122144",
        "000000011444",
        "000000000140",
    };
    if (id>=REGION_COUNT) {
        Color palette[]={0,INK,RGB(13,23,12),RGB(22,27,12),RGB(31,7,5)};
        for(int row=0;row<12;row++)
            for(int col=0;col<12;col++){
                char ch=myzornis[row][col];
                if(ch=='0') continue;
                for(int dy=0;dy<scale;dy++)
                    for(int dx=0;dx<scale;dx++)
                        VRAM[(y+row*scale+dy)*240+x+col*scale+dx]=palette[ch-'0'];
            }
        return;
    }
    static const char *const art[][12]={
        {"000001100000","000012210000","000123321000","001233332100",
         "012332233210","123322223321","122211112221","012133322110",
         "001222222100","000122221000","000011110000","000000000000"},
        {"001111111100","012222222210","012333332210","012222222210",
         "012333322210","012222222210","012333332210","012222222210",
         "011111112210","001222221210","000111111100","000000000000"},
        {"000111111000","001233332100","012334443210","123344443321",
         "123344433321","123333332221","012333322210","001222222100",
         "000111111000","000012210000","000001221000","000000110000"},
        {"000000011110","000000122310","001110123210","012321232100",
         "012233321000","001233210000","000122110000","000001101110",
         "000001112310","000001232100","000001121000","000000100000"},
        {"000110011000","001221122100","012222222210","122222222221",
         "122122221221","011122221110","000122221000","000123321000",
         "000122221000","000122221000","000111111000","000000000000"},
        {"000000000100","000000011000","000000100000","001111111100",
         "012222222210","123333342221","122222222221","123332211221",
         "123332211221","122222222221","011111111110","000000000000"},
        {"000000011110","000001122210","000012333210","000123332100",
         "001233322100","012333212100","012332121000","012321210000",
         "001212100000","000121000000","001210000000","011000000000"},
        {"000001100000","001001100100","001101101100","000112211000",
         "010012210010","011123321110","011123321110","010012210010",
         "000112211000","001101101100","001001100100","000001100000"}
    };
    static const uint8_t shape[]={0,1,2,3,4,2,5,6,2,7,2,5};
    static const Color color[]={RGB(26,18,5),RGB(25,18,10),RGB(22,16,8),RGB(12,21,11),
        RGB(15,21,11),RGB(11,15,24),RGB(16,18,8),RGB(15,17,24),RGB(26,13,7),
        RGB(13,21,26),RGB(12,13,15),RGB(23,10,9)};
    Color palette[]={0,INK,color[id],RGB(30,26,18),WHITE};
    map_sprite(x,y,art[shape[id]],12,palette,scale,0);
}

static void gift_center_text(int y,const char *s,Color color,int scale) {
    unsigned length=0; while(s[length]) length++;
    text((240-(int)length*6*scale)/2,y,s,color,scale);
}

/* OLD FEN's crossing bell: brass, salt-polished, one ring per voyage. */
static void gift_bell(int x,int y) {
    Color brass=RGB(29,22,8),dark=RGB(12,10,6),shine=RGB(31,27,15);
    rect(x+6,y+1,8,2,dark);
    rect(x+4,y+3,12,1,brass);rect(x+3,y+4,14,8,brass);
    rect(x+2,y+12,16,4,brass);rect(x+5,y+11,10,1,shine);
    rect(x+9,y+16,2,2,dark);
    rect(x+5,y+6,2,4,shine);
}
static void gift_details(void) {
    unsigned id=game_state.menu_row;
    rect(0,26,240,121,PAPER);
    if (!gift_slot_count(&game_state)) {
        rect(10,45,42,32,RGB(23,22,18)); rect(12,47,38,28,PAPER);
        rect(19,53,24,15,RGB(21,20,16)); rect(19,56,24,1,INK);
        rect(29,55,4,4,INK);
        text(65,52,"NO KEEPSAKES YET",INK,1);
        notebook_lines(12,91,36,"CLEAR A PROVINCE, THEN SPEAK TO ITS GUIDE AGAIN TO CLAIM YOUR GIFT.",INK);
        return;
    }
    if (id>REGION_COUNT+1 || !gift_owned(&game_state,id)) id=gift_next(&game_state,REGION_COUNT,0);
    unsigned district=id<REGION_COUNT?id/3:4;
    rect(10,33,58,57,district_inks[district]);
    rect(12,35,54,53,RGB(25,24,18));
    if (id<REGION_COUNT) gift_icon(21,43,3,id);
    else if (id==REGION_COUNT) myzornis_portrait(22,42);
    else gift_bell(22,40);
    text(78,40,reward_gift_name(id),INK,1);
    text(78,58,"FROM",NOTE,1);
    text(108,58,id<REGION_COUNT?trail_guides[id].guide:(id==REGION_COUNT?"THE COVER":"OLD FEN"),INK,1);
    text(78,73,id<REGION_COUNT?trail_guides[id].province:(id==REGION_COUNT?"FEATHER FIELD":"OPEN SEA"),district_panels[district],1);
    rect(10,96,220,1,RGB(22,22,17));
    /* Four full text rows fit above a separate pagination band. The cover
       gift needs all four; its last word used to share y=133 with the bars. */
    notebook_lines_bounded(11,99,36,136,reward_gift_note(id),INK);
    for (unsigned i=0;i<REGION_COUNT+2;i++) {
        int x=4+(int)i*17;
        rect(x,140,13,3,gift_owned(&game_state,i)?MUTED:RGB(24,24,20));
        if(i==id) rect(x,139,13,5,district_inks[district]);
    }
}

static void gifts_screen(void) {
    rect(0,0,240,160,PAPER);rect(0,0,240,24,INK);
    text(9,8,"KEEPSAKE CASE",WHITE,1);
    unsigned count=gift_slot_count(&game_state);
    number(count<10?181:175,8,count,GOLD,1);text(189,8,"/ 14",PAPER,1);
    gift_details();
    notebook_footer(count>1?GLYPH_LR " BROWSE":"","B / ESC BACK");
}

static void reward_anim_frame(void) {
    unsigned remaining=game_state.focus_ticks;
    if (remaining>REWARD_TICKS) remaining=REWARD_TICKS;
    unsigned frame=(REWARD_TICKS-remaining)>>2;
    static const uint8_t heights[]={8,4,1,0,1,2,2};
    int y=64+heights[frame];
    rect(88,59,64,50,RGB(25,24,18));
    if (game_state.reward_return==2) gift_bell(110,y+8);
    else if (game_state.reward_return==1) myzornis_portrait(100,y);
    else gift_icon(102,y,3,game_state.region);
    if(frame==2 || frame==3) {
        rect(93,y+4,5,1,WHITE);rect(95,y+2,1,5,WHITE);
        rect(143,y+25,3,1,WHITE);rect(144,y+24,1,3,WHITE);
    }
}

static void reward_anim_screen(void) {
    unsigned id=game_state.reward_return ? REGION_COUNT+game_state.reward_return-1 : game_state.region;
    rect(0,0,240,160,PAPER);rect(0,0,240,23,INK);
    gift_center_text(8,"KEEPSAKE RECEIVED",GOLD,1);
    gift_center_text(34,reward_gift_name(id),INK,2);
    reward_anim_frame();
    gift_center_text(119,"SAVED IN YOUR KEEPSAKE CASE",INK,1);
    notebook_footer("A / B CLOSE","TAKE YOUR TIME");
}
