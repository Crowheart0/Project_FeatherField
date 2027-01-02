/* The land shutter is lossless scene data. Rebuild the actual focused
   160 x 92 plate with the same assets, pixel offsets and colour transform.
   The mount, reticle and status bar are deliberately outside the print. */
static void print_land(unsigned id,PhotoPrint p,int ox,int oy,int scale) {
    unsigned scene=p.scene,h=(scene>>16)&3,filter=(scene>>18)&7;
    unsigned pose=(p.meta>>2)&3,beat=(scene>>21)&7,flip=(scene>>24)&1;
    int bx=scene&255,by=(scene>>8)&255;
    Color art[38*27];
    activity_pixels(art,id,pose,beat);
    watch_dirty=(WatchBox){40,4,200,96};
    for(int y=4;y<96;y++){
        Color *row=camera_output.watch[y-4];
        copy(row,backgrounds[h]+240*(y<18?0:y-18)+40,160);
        scene_branch(row,40,200,y,h);
    }
    for(int v=0;v<27;v++)for(int u=0;u<38;u++){
        Color c=art[38*v+u];
        if(c==0x8000u)continue;
        int x=bx+2*(flip?22-u:u-22),y=by+2*(v-13);
        watch_ink(x,y,c);watch_ink(x+1,y,c);watch_ink(x,y+1,c);watch_ink(x+1,y+1,c);
    }
    if(scene&(1u<<26))scene_weather(p.meta>>12&3);
    int stride=scale==1?2:1;
    for(int y=0;y<92;y+=stride){
        Color *row=camera_output.watch[y];
        if(stride==1 && !filter)copy((Color *)(VRAM+240*(oy+y)+ox),row,160);
        else for(int x=0;x<160;x+=stride)
            pixel(ox+((x*scale)>>1),oy+((y*scale)>>1),filter_color(row[x],filter));
    }
    sea_cache_valid=0;
}
static void draw_print(unsigned id,PhotoPrint p,unsigned mode,int ox,int oy,int scale){
    rect(ox-2,oy-2,80*scale+4,46*scale+4,INK);
    if(!p.meta){
        text(ox+13,oy+19,"NO PRINT",PAPER,1);return;
    }
    if(!p.points){
        Color art[38*27];activity_pixels(art,id,p.meta>>2&3,0);
        for(int y=0;y<27;y++)for(int x=0;x<38;x++)if(art[y*38+x]!=0x8000)
            rect(ox+(x+21)*scale,oy+(y+3)*scale,scale,scale,art[y*38+x]);
        text(ox+40*scale-18,oy+36*scale,"LEGACY",GOLD,1);
    }else if(id<30)print_land(id,p,ox,oy,scale);
    else{
        unsigned frame=mode==PRINT_FIRST?SEA_FIRST:mode==PRINT_PIN?SEA_PIN:mode==PRINT_LAST?SEA_LAST:id-30;
        const Color *image=sea_prints[frame];
        for(int y=0;y<46;y++)for(int x=0;x<48;x++){
            Color c=image[(y+1)*48+x];
            if(scale==1)pixel(ox+16+x,oy+y,c);
            else rect(ox+32+2*x,oy+2*y,2,2,c);
        }
    }
}
static const char *print_place(unsigned meta){
    unsigned m=meta>>6&15;
    return m<12?trail_guides[m].province:"PACIFIC";
}
static const char *print_when(unsigned meta){
    static const char *const leg[]={"DAY","LATE","NIGHT"};
    unsigned t=(meta>>4)&3;
    return t>2?"-":((meta>>6)&15)==SEA_MAP?leg[t]:time_names[t];
}
static const char *print_tip(unsigned points,int sea,int air){
    static const char *const land[]={"AIM FOR THE MIDDLE OF GREEN","KEEP THE WHOLE BIRD IN VIEW",
        "VISIT AT ITS BEST HOUR","WAIT FOR A DISTINCT POSE","PAN TOWARD THE CALL"};
    static const char *const ocean[]={"LET THE WHOLE BIRD ENTER","PAN TO THE CENTRE",
        "RELEASE AS IT CROSSES CENTRE","WATCH FOR RAISED WINGS","FOLLOW ONE BIRD AS IT MOVES"};
    unsigned low=21,which=0;
    for(unsigned i=0;i<5;i++,points>>=5)if((points&31)<low){low=points&31;which=i;}
    if(low==20)return "PERFECT SHOT";
    if(!sea && air && which==4)return "FOLLOW BEFORE YOU LOCK";
    if(!sea && air && which==2)return "TIME YOUR FIRST ATTEMPT";
    return sea?ocean[which]:land[which];
}
static void score_stars(int x,int y,unsigned score,Color on,Color off){
    static const unsigned shape[]={8,8,127,62,28,54,34};
    unsigned stars=print_stars(score);
    for(unsigned i=0;i<5;i++)for(int j=0;j<7;j++)for(int k=0;k<7;k++)
        if(shape[j]&(1u<<k))pixel(x+10*(int)i+k,y+j,i<stars?on:off);
}
static void print_detail(unsigned id){
    static const char *const modes[]={"BEST","FEED","SONG","REST","WINGS","LATEST","PINNED","FIRST"};
    static const char *const labels[]={"FOCUS","FRAME","TIMING","ACTION","TRACK"};
    unsigned mode=game_state.photo_mode;
    PhotoPrint p=album_view(&game_state,id,mode);
    rect(0,0,240,160,PAPER);rect(0,0,240,16,INK);
    text(7,5,p.meta && mode>=1 && mode<=4?"POSE":modes[mode],GOLD,1);
    if(p.meta)text(54,5,actions[p.meta>>2&3],PAPER,1);
    text_center(20,birds[id].name,INK,1);
    if(!p.meta){
        unsigned lead=mode?behavior_where(id,mode-1):0;
        text_center(49,"NO PRINT YET",INK,1);
        if(lead){
            unsigned v=lead-1,m=v>>8,t=(v>>4)&3;
            text_center(70,m<12?trail_guides[m].province:"PACIFIC",PINE,1);
            int offshore=id==30 || id==32 || id==34 || id==35;
            text_center(83,m<12?habitat_names[(v&15)/3]:offshore?"OUTER ROUTE":"EITHER ROUTE",INK,1);
            text_center(96,m<12?time_names[t]:id==36?"NIGHT / OUTER ALSO BY DAY":
                        id>=37?"ALL THREE WATCHES":"DAY OR LATE",INK,1);
            if(m==SEA_MAP)text_center(115,"A MARK IN THE GLASS",INK,1);
            if(mode==4 && m<12)text_center(115,"LOCK A FLYER THEN FOCUS",INK,1);
        }else text_center(81,GLYPH_LR " PICK A BEHAVIOR FOR A TIP",PINE,1);
    }else{
        draw_print(id,p,mode,7,32,2);
        if(p.points){
            score_stars(113,4,p.points,GOLD,MUTED);
            number(183,5,print_total(p.points),WHITE,1);text(203,5,"/100",PAPER,1);
            for(int j=0;j<5;j++){
                int y=33+19*j;unsigned value=(p.points>>(5*j))&31;
                text(176,y,labels[j],INK,1);number(219,y,value,INK,1);
                rect(176,y+9,55,4,RGB(23,23,19));rect(176,y+9,(int)value*11/4,4,GREEN);
            }
            text_center(138,print_tip(p.points,id>=30,p.scene>>25&1),INK,1);
        }else{
            text(177,51,"OLD FILE",INK,1);text(177,66,"NO SCORE",INK,1);
            text_center(138,"ARCHIVE / ORIGINAL FRAME UNKNOWN",INK,1);
        }
        text(7,128,print_place(p.meta),INK,1);text(85,128,print_when(p.meta),INK,1);
        if(id<30){
            text(128,128,season_names[(p.meta>>10)&3],INK,1);
            text(184,128,skies[(p.meta>>12)&3],INK,1);
        }else if(p.points)text(128,128,p.scene&512?"OPEN WATER":"INNER CHANNEL",INK,1);
    }
    rect(0,148,240,12,INK);
    const char *hint=GLYPH_LR " BEHAVIOR   B BACK";
    if(p.meta) {
        int unpin=album_will_unpin(&game_state,id,p);
        /* Only the most recent negative owns the improvement flags. Never
           attach a new-record label to a different best or pinned print. */
        if(mode==PRINT_LAST && (game_state.improved&8) && (game_state.improved&2))
            hint=unpin?GLYPH_LR " NEW POSE + BEST  A UNPIN  B BACK":GLYPH_LR " NEW POSE + BEST  A PIN  B BACK";
        else if(mode==PRINT_LAST && (game_state.improved&10)) {
            if(game_state.improved&8)
                hint=unpin?GLYPH_LR " NEW POSE  A UNPIN  B BACK":GLYPH_LR " NEW POSE  A PIN  B BACK";
            else hint=unpin?GLYPH_LR " NEW BEST  A UNPIN  B BACK":GLYPH_LR " NEW BEST  A PIN  B BACK";
        } else if(game_state.last_id)
            hint=unpin?GLYPH_LR " PRINT  TAB LAST  A UNPIN  B BACK":GLYPH_LR " PRINT  TAB LAST  A PIN  B BACK";
        else hint=unpin?GLYPH_LR " PRINT   A UNPIN   B BACK":GLYPH_LR " PRINT   A PIN   B BACK";
    }
    text_center(151,hint,PAPER,1);
}
static void album_print(unsigned id) {
    unsigned mask=behavior_possible(id),seen=game_state.behavior[id]&mask;
    unsigned n=rules_count(seen),possible=rules_count(mask);
    PhotoPrint p=album_view(&game_state,id,0);
    text_center(20,birds[id].name,INK,1);text_center(30,birds[id].scientific,INK,1);
    draw_print(id,p,0,10,44,1);
    if(p.meta){
        text(101,43,"BEST",INK,1);
        if(p.points){
            number(135,43,print_total(p.points),INK,1);
            score_stars(161,42,p.points,RGB(23,13,3),RGB(21,21,17));
        }else text(135,43,"ARCHIVE",NOTE,1);
        text(101,54,print_place(p.meta),INK,1);text(174,54,print_when(p.meta),INK,1);
        unsigned orig=game_state.origin[id],meta=game_state.first_context[id];
        text(101,65,"FIRST",NOTE,1);
        if(orig)text(140,65,print_place((orig-1)<<6),INK,1);
        if(meta){
            text(101,76,print_when(meta),INK,1);text(139,76,actions[(meta>>2)&3],INK,1);
        }
        text(101,87,game_state.favorite==id+1?"A UNPIN":"A PIN BEST",INK,1);
        if(game_state.last_id==id+1 && game_state.last_print.points){
            text(175,87,"LAST",PINE,1);
            number(205,87,print_total(game_state.last_print.points),PINE,1);
        }
    }else{
        text(102,49,"BEHAVIOR KEY",INK,1);
        text(102,66,"EMPTY BOX / TO FIND",INK,1);
        text(102,80,"DASH / UNAVAILABLE",INK,1);
    }
    text(8,98,"BEHAVIOR",INK,1);number(63,98,n,INK,1);text(70,98,"/",INK,1);number(77,98,possible,INK,1);
    if(n==possible)text(116,98,"SET COMPLETE",PINE,1);
    else text(110,98,p.meta?"ENTER FOR SCORE":"ENTER FOR SHOT TIPS",INK,1);
    for(unsigned j=0;j<4;j++){
        int x=8+57*(int)j,y=108,yes=!!(seen&(1u<<j)),can=!!(mask&(1u<<j));
        Color ink=yes?WHITE:can?INK:CARD_NOTE;
        rect(x,y,53,12,yes?RGB(5,13,11):can?RGB(25,26,21):RGB(28,27,22));
        if(!can)rect(x+4,y+6,7,1,CARD_NOTE);
        else if(!yes){rect(x+4,y+3,7,7,INK);rect(x+5,y+4,5,5,PAPER);}
        else{
            for(int k=0;k<3;k++)pixel(x+3+k,y+6+k,GOLD);
            for(int k=0;k<6;k++)pixel(x+5+k,y+8-k,GOLD);
        }
        text(x+16,y+3,actions[j],ink,1);
    }
    notebook_lines(8,124,37,birds[id].note,INK);
}
