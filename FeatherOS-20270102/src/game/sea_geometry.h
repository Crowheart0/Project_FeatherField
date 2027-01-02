#ifndef FEATHER_SEA_GEOMETRY_H
#define FEATHER_SEA_GEOMETRY_H
#include "rules.h"
/* Keep the recollection at x=4..43 and its name below the glass. */
enum { SEA_GLASS_LEFT=50, SEA_GLASS_RIGHT=238, SEA_POPUP_Y=132 };
static const char sea_wing_up[8][16] = {
    " 1           1 ", " 11         11 ", " 121       121 ", "  1221   1221  ",
    "   122212221   ", "     12221     ", "      121      ", "       1       "
};
static const char sea_wing_down[8][16] = {
    "       1       ", "      121      ", "     12221     ", "   122212221   ",
    "  1221   1221  ", " 121       121 ", " 11         11 ", " 1           1 "
};
/* Each pair of wings shares one 15x8 grid. Draw the tail and primaries
   in the same coordinates in both the lens and the shutter test. */
static inline char sea_feather(unsigned species,unsigned down,int x,int y) {
    int d=x<7?7-x:x-7, v=down?7-y:y;
    char c=down?sea_wing_down[y][x]:sea_wing_up[y][x];
    switch(species) {
    case 30: if((d==7 && v<2)||(d==1 && v==6))return '1'; break;
    case 31: if((v==3 && d>=2 && d<=6)||(v==4 && d==5))return '2'; break;
    case 32: if(d>=6 && v==0)return ' ';
             if(d==1 && v==7)return '3';
             break;
    case 33: if(v==7)return d==1?'1':' ';
             if(d>5 && v<2)return ' ';
             break;
    case 34: if(y>4 && d==y-4)return '3';
             if(y>5 && d==0)return ' ';
             break;
    case 35: if(y>4 && d==1)return '2';
             if(y>5 && d==0)return ' ';
             break;
    case 36: if(d==3 && v==2)return '1';
             if(d==4 && v==2)return '3';
             if(d==6 && v==0)return ' ';
             break;
    case 37: if(d>3)return v==3?'1':v==4 && d<=5?'2':' ';
             break;
    case 38: if(v==5 && d==3)return '3';
             if(v==6 && d==1)return '1';
             break;
    }
    return c;
}
static inline int sea_in_circle(int dx,int dy,int r) { return dx*dx+dy*dy<=r*r; }
static inline int sea_radius(const volatile GameState *g) { return g->scope?SEA_MONOC_R:SEA_BINOC_R; }
static inline int sea_track_radius(const volatile GameState *g) { return g->scope?14:26; }
static inline int sea_clamp_pan(const volatile GameState *g,int pan) {
    int r=sea_radius(g),lo=SEA_GLASS_LEFT+r-SEA_CENTER_X,hi=SEA_GLASS_RIGHT-r-SEA_CENTER_X;
    return pan<lo?lo:(pan>hi?hi:pan);
}
static inline int sea_sprite_scale(const volatile GameState *g,unsigned size) {
    int scale=(int)size+1+(g->scope?1:0);
    return scale>3?3:scale;
}
static inline int sea_project_x(const volatile GameState *g,int x) {
    int cx=SEA_CENTER_X+g->sea_pan;
    return cx+(x-cx)*(g->scope?SEA_ZOOM:1);
}
static inline int sea_project_y(const volatile GameState *g,int y) {
    return SEA_CENTER_Y+(y-SEA_CENTER_Y)*(g->scope?SEA_ZOOM:1);
}
/* Mark precisely a visible coloured wing pixel, including birds clipped at
   the rim. This is the same glyph, projection, scale and circle as rendering. */
static inline int sea_bird_visible(const volatile GameState *g,unsigned i) {
    int scale=sea_sprite_scale(g,g->flock[i].size),r=sea_radius(g);
    int cx=SEA_CENTER_X+g->sea_pan;
    int px=sea_project_x(g,g->flock[i].x>>4)-(15*scale)/2;
    int py=sea_project_y(g,g->flock[i].y)-4*scale;
    /* The plate paints later slots on top, even after a mark. Only test
       those sprites whose boxes overlap this one. Ignore the HUD tick. */
    struct Cover { int x,y,scale; unsigned species; } front[SEA_FLOCK-1];
    unsigned count=0, down=(g->sea_clock/6)&1u;
    for(unsigned j=i+1;j<SEA_FLOCK;j++) {
        if(g->flock[j].state==SEA_GONE)continue;
        int s=sea_sprite_scale(g,g->flock[j].size);
        int left=sea_project_x(g,g->flock[j].x>>4)-(15*s)/2;
        int top=sea_project_y(g,g->flock[j].y)-4*s;
        if(left>=px+15*scale || top>=py+8*scale || left+15*s<=px || top+8*s<=py)continue;
        if(left==px && top==py && scale==s && g->flock[j].species==g->flock[i].species)return 0;
        front[count++]=(struct Cover){left,top,s,g->flock[j].species};
    }
    for(int y=0;y<8;y++)for(int x=0;x<15;x++) {
        if(sea_feather(g->flock[i].species,down,x,y)==' ')continue;
        for(int dy=0;dy<scale;dy++)for(int dx=0;dx<scale;dx++) {
            int sx=px+x*scale+dx,sy=py+y*scale+dy;
            if(!sea_in_circle(sx-cx,sy-SEA_CENTER_Y,r))continue;
            unsigned k=0;
            for(;k<count;k++) {
                int s=front[k].scale;
                unsigned u=(unsigned)(sx-front[k].x),v=(unsigned)(sy-front[k].y);
                if(u>=15u*s || v>=8u*s)continue;
                /* Constant divisors keep the cartridge independent of libgcc. */
                if(s==2){u/=2u;v/=2u;}
                else if(s==3){u/=3u;v/=3u;}
                if(sea_feather(front[k].species,down,(int)u,(int)v)!=' ')break;
            }
            if(k==count)return 1;
        }
    }
    return 0;
}
#endif
