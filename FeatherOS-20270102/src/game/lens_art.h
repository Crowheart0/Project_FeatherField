/* Two circular fields of view, joined where their scanlines overlap. */
#include "reward.h"
enum { LENS_LEFT=86, LENS_RIGHT=154, LENS_Y=50, LENS_RADIUS=46 };
/* Keepsake filters tint the whole field view on the way to VRAM. */
static Color filter_color(Color c,unsigned f) {
    unsigned r=c&31u,g=(c>>5)&31u,b=(c>>10)&31u;
    if(f==FILTER_SEPIA) { unsigned y=(r*5+g*9+b*2)>>4; return RGB(y+6>31?31:y+6,y,y>4?y-4:0); }
    if(f==FILTER_MOON) return RGB((r*4+g*3+b*9)>>4,(r*3+g*5+b*8)>>4,(r*2+g*3+b*11)>>4);
    if(f==FILTER_SUNSET) return RGB((r*11+g*3+b*2)>>4,(r*4+g*8+b*4)>>4,(r*2+g*4+b*10)>>4);
    if(f==FILTER_INK) { unsigned y=(r*2+g*4+b*2)>>3; return RGB(y,y,y); }
    return c;
}
static Color lens_filter(Color c){return filter_color(c,game_state.filter);}
static const uint8_t lens_half_width[LENS_RADIUS+1]={46,45,45,45,45,45,45,45,45,45,44,44,44,44,43,43,43,42,42,41,41,40,40,39,39,38,37,37,36,35,34,33,33,32,30,29,28,27,25,24,22,20,18,16,13,9,0};
static int lens_width(int y) {
    int d=y-LENS_Y;
    if(d<0) d=-d;
    return d>LENS_RADIUS?-1:lens_half_width[d];
}
static void lens_span(int x,int y,const Color *src,int width,int left,int right) {
    int begin=x>left?x:left,end=x+width<right+1?x+width:right+1;
    if(end<=begin) return;
    if(!game_state.filter)
        copy((Color *)(VRAM+y*240+begin),src+begin-x,(unsigned)(end-begin));
    else {
        Color *dst=(Color *)(VRAM+y*240+begin);
        const Color *s=src+begin-x;
        for(int i=begin;i<end;i++) *dst++=lens_filter(*s++);
    }
}
static void lens_row(int x,int y,const Color *src,int width) {
    int half=lens_width(y);
    if(half<0) return;
    if(2*half>=LENS_RIGHT-LENS_LEFT-1)
        lens_span(x,y,src,width,LENS_LEFT-half,LENS_RIGHT+half);
    else {
        lens_span(x,y,src,width,LENS_LEFT-half,LENS_LEFT+half);
        lens_span(x,y,src,width,LENS_RIGHT-half,LENS_RIGHT+half);
    }
}
static void lens_backdrop(unsigned habitat) {
    unsigned back=game_state.region==SEA_MAP?3+habitat:habitat;
    rect(0,0,240,98,INK);
    for(int y=4;y<=96;y++) {
        int row=y<18?0:y-18;
        lens_row(0,y,backgrounds[back]+row*240,240);
    }
}
