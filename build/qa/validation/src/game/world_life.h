/* The three stations share collision coordinates with the campaign rules.
 * Small birds sample the real field-guide plumage, then animate independently.
 * Only the three resident sprite tiles live in EWRAM, including in snapshots. */
typedef struct {int x,y,w,h;} WorldPatch;
static WorldPatch world_old_bird[3],world_old_flock;
static Color world_birds[3][9][13];
static unsigned world_bird_key[3];

static void world_restore(WorldPatch p) {
    if(p.x<0){p.w+=p.x;p.x=0;}
    if(p.y<16){p.h+=p.y-16;p.y=16;}
    if(p.x+p.w>240)p.w=240-p.x;
    if(p.y+p.h>117)p.h=117-p.y;
    if(p.w<=0 || p.h<=0)return;
    /* Include transparent holes in the player sprite. The foreground pass
       redraws any actor intersecting either the old or new dirty region. */
    for(int row=0;row<p.h;row++) {
        int y=p.y+row;
        copy((Color *)(VRAM+y*240+p.x),map_terrain+(y-16)*240+p.x,(unsigned)p.w);
    }
}
static int world_bank_x(unsigned map,unsigned habitat){
    return 8+16*(int)world_perch_x(map,habitat);
}
static int world_bank_y(unsigned map,unsigned habitat){
    return 40+14*(int)world_perch_y(map,habitat);
}
static void world_pixel(int x,int y,Color c) {
    if(y>=16 && y<117) pixel(x,y,c);
}
static void world_line(int x,int y,int x2,int y2,Color c) {
    int dx=x2>x?x2-x:x-x2, sx=x<x2?1:-1;
    int dy=y2>y?y-y2:y2-y, sy=y<y2?1:-1,err=dx+dy;
    for(;;) { int e; world_pixel(x,y,c); if(x==x2&&y==y2) break;
        e=err+err; if(e>=dy) {err+=dy;x+=sx;} if(e<=dx) {err+=dx;y+=sy;}
    }
}
static void world_landmarks(unsigned map) {
    for(unsigned h=0;h<3;h++){
        int x=world_bank_x(map,h),y=world_bank_y(map,h);
        if(map==SEA_MAP){
            if(h==0){
                /* The bow rail: posts and a rope, with white spray in motion. */
                rect(x-6,y-3,3,8,RGB(11,12,10));rect(x+4,y-3,3,8,RGB(11,12,10));
                rect(x-2,y-6,10,2,RGB(20,21,19));
                world_line(x-6,y-3,x+6,y-6,RGB(20,21,19));
            } else if(h==1) {
                rect(x-12,y-2,25,6,RGB(10,16,14));rect(x-15,y,30,2,RGB(10,16,14));
                rect(x-11,y-1,23,4,RGB(12,22,23));rect(x-13,y,26,2,RGB(12,22,23));
            } else {
                /* The stern lantern, lit for the night run. */
                rect(x+4,y-9,5,9,RGB(11,12,11));
                rect(x+3,y-12,7,4,RGB(17,18,15));
                rect(x+5,y-8,2,2,RGB(31,24,7));world_pixel(x+6,y-9,GOLD);
            }
            continue;
        }
        if(h==0){
            map_tree(x-5,y+2,(map/3)==3);
            world_line(x-5,y-2,x+8,y-4,RGB(10,13,9));
            rect(x+3,y-5,6,1,RGB(20,16,10));
        } else if(h==1) {
            rect(x-12,y-2,25,6,RGB(10,16,14));rect(x-15,y,30,2,RGB(10,16,14));
            rect(x-11,y-1,23,4,RGB(12,22,23));rect(x-13,y,26,2,RGB(12,22,23));
            world_line(x-10,y-2,x-11,y-9,RGB(12,16,9));rect(x-12,y-10,2,3,RGB(20,15,9));
            world_line(x+10,y-2,x+12,y-6,RGB(12,16,9));
        } else {
            for(int i=0;i<7;i++){
                int px=x-10+i*3,py=y+(i&1);world_line(px,py,px-2,py-4,RGB(10,17,10));
                world_line(px,py,px+1,py-3,RGB(16,21,12));
                if(i%3==0){world_pixel(px-2,py-5,RGB(30,21,11));world_pixel(px-3,py-6,WHITE);}
            }
        }
    }
    /* The tide post occupies the preceding square on the coast. The arrow
       board belongs to its own exit tile and keeps the pass accessible. */
    int x=8+16*(int)world_exit_x(map),y=30+14*(int)world_exit_y(map);
    if(map==REGION_COUNT-1 && (game_state.cleared_mask&(1u<<map))) {
        map_boat(x-16,y-2);
    } else {
        rect(x-1,y-10,3,10,RGB(11,12,10));rect(x-7,y-18,13,10,INK);
        rect(x-6,y-17,11,8,GOLD);rect(x-4,y-14,6,2,INK);
        world_line(x,y-16,x+3,y-13,INK);world_line(x+3,y-13,x,y-10,INK);
    }
    /* The west edge walks back to the previous map. */
    if (map>=1 && map<SEA_MAP) {
        int wx=8+16*0,wy=30+14*(int)world_west_y(map);
        rect(wx-1,wy-10,3,10,RGB(11,12,10));rect(wx-5,wy-18,13,10,INK);
        rect(wx-4,wy-17,11,8,GOLD);rect(wx-2,wy-14,6,2,INK);
        world_line(wx-3,wy-16,wx,wy-13,INK);world_line(wx,wy-13,wx-3,wy-10,INK);
    }
}
static void world_load_bird(unsigned h,unsigned id) {
    if(world_bird_key[h]==id+1) return;
    Color art[38*27];
    bird_pixels(art,(int)id,0);
    for(int v=0;v<9;v++) for(int u=0;u<13;u++)
        world_birds[h][v][u]=art[(v*3+1)*38+u*3];
    world_bird_key[h]=id+1;
}
static void world_life(unsigned map,int incremental) {
    unsigned beat=game_state.world_ticks>>3;
    if(incremental) {
        world_restore(world_old_flock);
        for(unsigned h=0;h<3;h++){
            world_restore(world_old_bird[h]);
            WorldPatch bank={world_bank_x(map,h)-15,world_bank_y(map,h)-14,31,20};
            world_restore(bank);
        }
        WorldPatch alert={8+16*(int)game_state.map_x-6,30+14*(int)game_state.map_y-30,18,17};
        world_restore(alert);
    }
    /* Distant pairs pass across the skyline while the player is stationary. */
    int fx=(int)((beat*2+map*17)%252)-12,fy=23+(int)((beat/5+map)&3);
    for(int i=0;i<2;i++) {
        int xx=fx+i*7,yy=fy+i*2;
        world_pixel(xx,yy,RGB(8,13,14));world_pixel(xx+1,yy+((beat+i)&1),RGB(8,13,14));world_pixel(xx+2,yy,RGB(8,13,14));
    }
    world_old_flock=(WorldPatch){fx,fy,11,4};
    for(unsigned h=0;h<3;h++){
        unsigned slot=world_perch_slot(&game_state,h),id=region_species(map,slot);
        unsigned phase=(beat+h*3+map)&7u;
        int bx=world_bank_x(map,h),by=world_bank_y(map,h);
        int x=bx+(h==0?5:0),y=by-(h==0?8:5);
        int flush=game_state.flush_ticks && game_state.wild_slot/3==h;
        if(h==0) {
            if(map==SEA_MAP) {
                /* White spray breaks over the bow rail. */
                int sway=phase>=4;
                world_line(bx-3,by-9,bx+sway,by-12,RGB(25,28,30));
                world_pixel(bx+sway+1,by-13,RGB(30,30,29));world_pixel(bx+sway-1,by-13,RGB(30,30,29));
                y-=(phase==4 || phase==5)?2:0;
            } else {
                int sway=phase>=4;
                world_line(bx-3,by-11,bx+sway,by-13,RGB(18,23,12));
                world_pixel(bx+sway+1,by-14,RGB(24,25,13));y-=(phase==4 || phase==5)?2:0;
            }
        } else if(h==1) {
            rect(bx-9+(int)(phase/2),by+1,4,1,RGB(23,28,25));
            rect(bx+3+(int)(phase/2),by+2,3,1,RGB(23,28,25));
            x+=(phase<4?(int)phase:7-(int)phase)-2;y+=(phase==1 || phase==2);
        } else {
            if(map==SEA_MAP) {
                /* The stern lantern glows and dims with the swell. */
                int glow=phase>=4;
                rect(bx+5,by-7,2,3,glow?RGB(31,25,7):RGB(22,16,6));
                world_pixel(bx+6,by-8,glow?GOLD:RGB(24,17,7));
                x+=phase>=4?2:0;y-=phase==3 || phase==4;
            } else {
                int tip=phase>=4;world_line(bx+5,by,bx+7+tip,by-6,RGB(13,18,9));
                world_pixel(bx+7+tip,by-7,GOLD);x+=phase>=4?2:0;y-=phase==3 || phase==4;
            }
        }
        int flight=0;
        if(flush) {
            /* Away for 60 ticks, gone for thirty seconds, then home for 60:
               a flushed bird stays away a very long while. */
            flight=1800-(int)game_state.flush_ticks;
            if (flight>=60 && flight<1740) continue; /* the perch is empty */
            int arc=flight<60?flight:1800-flight;
            int dir=flight<60?((bx<120)?1:-1):((bx<120)?-1:1);
            x+=dir*(arc*3/4);
            y-=arc*3/4;
        }
        world_load_bird(h,id);
        int flip=(h==1 && phase>=4) ||
                (flush && ((flight<60 && bx>=120) || (flight>=1740 && bx<120)));
        for(int v=0;v<9;v++) for(int u=0;u<13;u++) {
            Color c=world_birds[h][v][u];
            if(c!=0x8000u)world_pixel(x+(flip?6-u:u-6),y+v-4,c);
        }
        if(flush){
            int tip=(phase&1)?-7:2;
            world_line(x-1,y,x-5,y+tip,bird_styles[id].edge);
            world_line(x,y,x-4,y+tip,bird_styles[id].wing_light);
        }
        world_old_bird[h]=(WorldPatch){x-7,y-8,15,14};
    }
}
