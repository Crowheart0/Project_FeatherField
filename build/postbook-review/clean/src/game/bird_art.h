/* Original 38x27 pixel birds. Each has a continuous head/body, with the bill,
 * crest, tail and folded wing drawn at native resolution for the field guide.
 * Included after the game's Color, RGB and pixel definitions. */
#define BIRD_W 38
#define BIRD_H 27
#define BIRD_PAD 6
#define CLEAR_PIXEL 0x8000u
typedef struct {
    Color coat, shade, light, wing, wing_light, edge, feet;
} BirdStyle;
static const BirdStyle bird_styles[SPECIES_COUNT]={
    {RGB(22,17,12),RGB(16,12,9),RGB(27,22,16),RGB(16,12,9),RGB(23,18,12),RGB(9,9,8),RGB(23,13,8)},
    {RGB(24,26,19),RGB(19,22,14),RGB(29,29,23),RGB(14,18,10),RGB(20,23,13),RGB(8,11,9),RGB(13,13,10)},
    {RGB(25,20,20),RGB(20,15,16),RGB(29,25,24),RGB(17,14,13),RGB(24,19,17),RGB(11,10,11),RGB(25,14,13)},
    {RGB(22,18,12),RGB(16,13,9),RGB(28,25,18),RGB(14,12,9),RGB(23,19,12),RGB(10,10,8),RGB(29,19,6)},
    {RGB(31,31,28),RGB(25,28,25),RGB(31,31,31),RGB(27,29,27),RGB(31,31,30),RGB(12,17,16),RGB(31,24,6)},
    {RGB(28,29,25),RGB(21,24,22),RGB(31,31,28),RGB(16,20,21),RGB(23,26,25),RGB(8,12,14),RGB(29,23,9)},
    {RGB(20,14,9),RGB(13,9,7),RGB(28,24,18),RGB(16,11,7),RGB(23,18,13),RGB(5,4,4),RGB(31,26,6)},
    {RGB(8,11,13),RGB(5,7,9),RGB(13,16,18),RGB(5,8,11),RGB(11,15,17),RGB(3,5,7),RGB(19,13,8)},
    {RGB(18,21,26),RGB(11,14,19),RGB(30,30,28),RGB(14,17,22),RGB(25,26,27),RGB(3,5,7),RGB(31,29,4)},
    {RGB(26,22,18),RGB(22,14,10),RGB(31,28,23),RGB(13,15,16),RGB(20,21,20),RGB(9,8,9),RGB(13,11,10)},
    {RGB(26,18,11),RGB(17,11,12),RGB(31,27,21),RGB(9,16,15),RGB(19,22,13),RGB(8,8,10),RGB(30,17,7)},
    {RGB(23,24,24),RGB(17,18,21),RGB(29,28,26),RGB(10,14,23),RGB(17,21,29),RGB(5,7,12),RGB(28,11,6)},
    {RGB(24,22,20),RGB(18,17,16),RGB(30,27,23),RGB(9,17,23),RGB(14,23,29),RGB(5,8,11),RGB(10,11,12)},
    {RGB(30,30,27),RGB(23,26,25),RGB(31,31,31),RGB(26,28,27),RGB(31,31,30),RGB(11,15,16),RGB(9,11,12)},
    {RGB(26,19,13),RGB(19,13,10),RGB(31,25,17),RGB(17,11,8),RGB(23,16,11),RGB(10,8,7),RGB(19,14,12)},
    {RGB(28,26,21),RGB(22,19,16),RGB(31,30,26),RGB(15,13,12),RGB(21,18,15),RGB(7,8,9),RGB(12,11,10)},
    {RGB(17,8,6),RGB(12,6,6),RGB(22,12,8),RGB(3,15,23),RGB(5,25,28),RGB(6,7,10),RGB(29,10,7)},
    {RGB(12,19,12),RGB(7,13,10),RGB(17,23,13),RGB(7,13,13),RGB(13,19,14),RGB(4,7,9),RGB(12,11,10)},
    {RGB(9,11,12),RGB(6,7,9),RGB(14,16,17),RGB(6,8,10),RGB(12,14,15),RGB(3,5,7),RGB(29,21,8)},
    {RGB(13,9,9),RGB(8,6,8),RGB(20,14,11),RGB(16,13,10),RGB(22,18,14),RGB(6,7,8),RGB(15,18,17)},
    {RGB(30,30,28),RGB(24,26,26),RGB(31,31,31),RGB(26,28,28),RGB(31,31,30),RGB(11,14,15),RGB(26,13,13)},
    {RGB(20,23,12),RGB(14,18,10),RGB(25,27,14),RGB(10,13,11),RGB(16,19,11),RGB(6,9,7),RGB(19,15,11)},
    {RGB(22,16,10),RGB(14,10,7),RGB(29,26,22),RGB(17,12,8),RGB(25,21,16),RGB(5,5,5),RGB(31,27,7)},
    {RGB(29,29,27),RGB(20,22,23),RGB(31,31,30),RGB(26,26,25),RGB(30,30,29),RGB(6,8,11),RGB(29,9,9)},
    {RGB(29,8,5),RGB(22,8,5),RGB(31,25,4),RGB(9,18,13),RGB(28,20,5),RGB(10,7,5),RGB(25,20,8)},
    {RGB(14,11,9),RGB(8,7,6),RGB(31,30,27),RGB(10,8,7),RGB(18,15,12),RGB(3,3,4),RGB(31,28,8)},
    {RGB(26,20,10),RGB(18,12,6),RGB(31,28,21),RGB(18,12,5),RGB(26,23,15),RGB(7,6,4),RGB(16,13,9)},
    {RGB(29,30,28),RGB(23,25,25),RGB(31,31,29),RGB(10,12,13),RGB(22,23,22),RGB(8,10,9),RGB(9,11,10)},
    {RGB(19,16,12),RGB(14,11,9),RGB(24,22,18),RGB(16,13,10),RGB(23,19,14),RGB(8,7,6),RGB(17,14,11)},
    {RGB(30,30,28),RGB(22,24,24),RGB(31,31,30),RGB(25,27,27),RGB(31,31,29),RGB(7,9,10),RGB(9,10,10)},
    {RGB(31,30,28),RGB(23,24,24),RGB(31,31,29),RGB(5,7,9),RGB(14,16,17),RGB(10,11,11),RGB(20,20,14)},
    {RGB(22,14,9),RGB(15,9,6),RGB(28,22,14),RGB(9,7,6),RGB(17,12,8),RGB(7,6,5),RGB(28,25,8)},
    {RGB(31,30,28),RGB(23,24,25),RGB(31,31,31),RGB(6,8,10),RGB(15,17,18),RGB(10,12,12),RGB(27,8,7)},
    {RGB(12,11,10),RGB(7,7,6),RGB(18,16,14),RGB(8,8,7),RGB(21,19,16),RGB(4,4,4),RGB(8,7,7)},
    {RGB(31,30,28),RGB(21,22,24),RGB(31,31,31),RGB(5,7,9),RGB(14,16,18),RGB(10,11,12),RGB(20,16,10)},
    {RGB(31,30,28),RGB(22,23,24),RGB(31,31,31),RGB(6,8,10),RGB(15,17,19),RGB(10,12,12),RGB(26,22,10)},
    {RGB(21,22,24),RGB(15,16,18),RGB(28,29,29),RGB(5,6,8),RGB(12,13,15),RGB(9,10,11),RGB(24,17,13)},
    {RGB(19,14,9),RGB(13,10,7),RGB(30,29,25),RGB(9,8,7),RGB(15,12,9),RGB(7,6,5),RGB(25,20,14)},
    {RGB(12,11,11),RGB(8,8,8),RGB(19,18,17),RGB(5,5,6),RGB(20,19,18),RGB(6,6,7),RGB(16,12,10)}

};
static int bird_inside(int u,int v) {
    static const uint8_t left[21]={12,10,8,7,6,5,5,4,4,4,4,4,4,4,5,5,6,7,8,10,12};
    return v>=2 && v<=22 && u>=left[v-2] && u<=32-left[v-2];
}
static void bird_block(Color *art,int u,int v,int w,int h,Color c) {
    u+=BIRD_PAD;
    for(int row=0;row<h;row++) for(int col=0;col<w;col++)
        if((unsigned)(u+col)<BIRD_W && (unsigned)(v+row)<BIRD_H)
            art[(v+row)*BIRD_W+u+col]=c;
}
/* Field marks follow the round body contour; highlights and the eye sit above them. */
static Color field_plumage(int id,int x,int y,Color coat) {
    const Color ink=RGB(5,7,10),white=RGB(31,30,27);
    switch(id) {
    case 3: /* Spot-billed duck: dark crown, pale face, a yellow bill tip. */
        if(y<=4) return RGB(9,9,7);
        if(y<=6 && x>=12 && x<=16) return RGB(31,22,4);
        if(x>=15 && y>=6 && y<=11) return white;
        break;
    case 24:
        if(y<7) return RGB(31,24,4);
        if(y<13 && x<21) return (y%3)?RGB(30,14,2):ink;
        break;
    case 25: /* White-tailed eagle: dark body, pale shoulders, white wedge. */
        if(y<=6) return RGB(20,17,13);
        if(y>=18 && x>=12+(y-18)*2) return white;
        if(x<=11 && y>=9 && y<=13) return RGB(25,23,19);
        break;
    case 26:
        if(y<7 || (x>19 && y<14)) return white;
        if(y<10 || (x>21 && y<16)) return ink;
        break;
    case 27:
        if(y<5 && x>12) return RGB(30,5,5);
        if(x>18 && y<18) return ink;
        break;
    case 28:
        if(x>18 && y>11 && y<17) return x==19 || y==16?white:ink;
        if((x+2*y)%7==0) return RGB(11,9,7);
        break;
    case 29:
        if(x>=17 && y>=7 && y<14) return ink;
        break;
    /* Pelagic birds: clean white or sooty bodies with sharp head marks. */
    case 30: /* Masked booby: black mask, dark tail. */
        if(x>=17 && y>=6 && y<=12) return ink;
        if(y>=21) return ink;
        break;
    case 31: /* Brown booby: white belly under a dark hood. */
        if(y>=13 && x>=12 && x<=24) return white;
        if(y>=21) return ink;
        break;
    case 32: /* Red-footed booby: dark flight feathers on white. */
        if(x>=19 && y>=13) return ink;
        break;
    case 33: /* Swinhoe's storm-petrel is sooty throughout. */
        if(y<=5)return RGB(10,9,8);
        break;
    case 34: /* Red-tailed tropicbird: broad black mask. */
        if(x>=16 && y>=6 && y<=11) return ink;
        break;
    case 35: /* White-tailed tropicbird: narrow eye line, golden wash. */
        if(x>=17 && y>=6 && y<=9) return ink;
        if(y<=5 && x>=14) return RGB(31,28,18);
        break;
    case 36: /* Bonin petrel: white forehead, dark cap, pale underparts. */
        if(y>=6 && y<=9 && x<=20) return ink;
        if(y>=16) return white;
        break;
    case 37: /* Streaked shearwater: pale streaky forehead, white below. */
        if(y<=6) return white;
        if(y>=15) return white;
        if(y>=8 && y<=10 && x<=14) return RGB(17,13,9);
        break;
    case 38: /* Bulwer's petrel: a sooty body, slightly paler face. */
        if(y<=8 && x>=14) return RGB(18,17,16);
        break;
    case 9: /* Rust cap, dark eye stripe, black bib on a pale cheek. */
        if(y<=6) return RGB(25,13,7);
        if(y<=10 && x>=12) return ink;
        if(y<=15 && x>=15) return white;
        if(x>=21 && y<=18) return ink;
        break;
    case 10: /* The male's cream eyebrow sweeps up from its orange ruff. */
        if(y<=5) return RGB(5,15,13);
        if(y<=10 && 5*(y-5)>=x-16 && x>=10) return white;
        if(y<=15 && x>=15) return RGB(29,15,5);
        if(y<=19 && x>=18) return RGB(15,9,17);
        if(y>=20) return white;
        break;
    case 11:
        if(y<6 && x<=17) return white;
        if(y<=12 || (x>18 && y<=15)) return ink;
        if(x<13) return RGB(11,15,23);
        break;
    case 12:
        if(y<=8 || (y<=11 && x<=17)) return ink;
        if(x>=18 && y<=15) return white;
        break;
    case 13:
        if(x>=15 && y>=14 && y<=16) return RGB(29,24,16);
        if(x>=25 && y>=9 && y<=12) return RGB(21,19,14);
        break;
    case 14: /* Two bold whisker strokes down the parrotbill's buff face. */
        if(y<=7) return RGB(23,16,12);
        if(x>=15 && y<=15) {
            if(x>=19-(y-9)/2 && x<=20-(y-9)/2 && y>=9) return ink;
            return RGB(30,24,17);
        }
        break;
    case 15:
        if(y<=9 || (x<18 && y<=14)) return ink;
        if(x>=16 && y<=15) return white;
        if(x>=17 && x<=20 && y>=15 && y<=17) return ink;
        if(x<11 && y>=19) return RGB(26,7,7);
        break;
    case 16:
        if(x<13 && y>=7) return RGB(4,20,26);
        if(x>=19 && y>=12 && 3*(y-17)<=x-19) return white;
        break;
    case 17: /* Male's iridescent crown and throat above a scarlet chest. */
        if(y<=7) return x<18?RGB(4,16,15):RGB(5,22,18);
        if(y<=12 && x>=17) return RGB(9,9,20);
        if(y<=16 && x>=15) return RGB(25,5,8);
        if(y>=17 && x>=14) return RGB(26,25,10);
        break;
    case 18:
        if(x>=18 && y>=7 && y<=10) return RGB(13,12,10);
        break;
    case 19:
        if(y<=13 && x>=14) return white;
        if(x>=12 && x<=16 && y<=14) return RGB(30,23,7);
        if(y<=15 && x>=9 && x<=12) return ink;
        break;
    case 20:
        if(x>=19 && y>=6 && y<=12 && x+y>=29) return RGB(27,8,7);
        break;
    case 21:
        if(y>=7 && y<=14 && x>=18) return RGB(30,26,8);
        if(y>=15 && y<=18 && x>=16) return RGB(30,16,5);
        if(y>=19 && x>=15) return RGB(29,26,17);
        break;
    case 22: /* Sparrowhawk: rufous barring over a pale breast, dark cap. */
        if(y<=7) return RGB(17,12,8);
        if(y>=12 && x>=11 && x<=25 && (x+y)%4==0) return RGB(24,13,7);
        if(y>=10 && y<=20 && x>=16) return RGB(30,27,22);
        break;
    case 23:
        if(x>=16 && y>=6 && y<=12) return RGB(28,6,8);
        if(y<=6 || (y>=13 && x>=16) || y>=20) return ink;
        break;
    }
    return coat;
}

/* A stepped tail can turn up at the tip, hang low, or form a long pennant. */
static void field_tail(Color *art,int tip,int tip_y,Color feather,Color tip_color) {
    int y=tip_y, rise=18-tip_y, step=rise<0?-1:1, error=0;
    if(rise<0) rise=-rise;
    for(int x=tip;x<=7;x++) {
        bird_block(art,x,y,1,3,RGB(6,8,10));
        bird_block(art,x,y+1,1,1,x<=tip+2?tip_color:feather);
        error+=rise;
        if(error>=7-tip) { y+=step; error-=7-tip; }
    }
}

static void field_marks(Color *art,int id,const BirdStyle *s) {
    const Color ink=RGB(5,7,10),white=RGB(31,30,27),red=RGB(28,8,7),amber=RGB(30,18,5);
    switch(id) {
    case 24: case 26:
        field_tail(art,-6,23,s->wing_light,id==24?amber:white);
        for(int i=0;i<4;i++) bird_block(art,-5+3*i,21-i,1,2,ink);
        bird_block(art,15,1,6,2,s->light);
        break;
    case 25: /* Short white wedge, no pheasant crest or streamers. */
        field_tail(art,0,21,white,white);
        bird_block(art,25,9,5,2,RGB(31,26,7));
        break;
    case 27: bird_block(art,15,2,6,2,red);break;
    case 28: bird_block(art,14,0,3,4,s->edge);break;
    case 29: bird_block(art,22,8,5,3,ink);break;
    case 9:
        field_tail(art,-1,21,s->wing,white);
        bird_block(art,9,16,4,1,s->light);
        break;
    case 10: /* Two upright orange sail feathers above the folded wing. */
        bird_block(art,4,8,2,7,s->edge);
        bird_block(art,5,9,2,7,RGB(30,17,4));
        bird_block(art,7,10,2,6,amber);
        bird_block(art,9,12,2,3,RGB(27,12,4));
        bird_block(art,12,16,4,1,white);
        bird_block(art,13,18,4,1,ink);
        break;
    case 11:
        field_tail(art,-6,23,s->wing_light,white);
        bird_block(art,-2,23,2,1,ink);
        bird_block(art,7,16,3,1,white);
        break;
    case 12:
        field_tail(art,-5,20,s->wing_light,RGB(24,26,26));
        bird_block(art,8,16,5,2,s->wing_light);
        break;
    case 13:
        bird_block(art,9,4,5,1,s->shade);
        bird_block(art,6,5,5,1,white);
        bird_block(art,5,6,3,1,s->shade);
        bird_block(art,12,23,1,3,ink);
        bird_block(art,21,23,1,3,ink);
        break;
    case 14:
        field_tail(art,-1,22,s->wing_light,s->wing);
        bird_block(art,8,13,2,3,s->shade);
        bird_block(art,11,14,2,3,s->shade);
        bird_block(art,14,15,1,2,s->shade);
        break;
    case 15:
        bird_block(art,15,0,2,4,ink);
        bird_block(art,17,1,2,3,ink);
        bird_block(art,17,10,3,2,red);
        bird_block(art,18,12,2,1,red);
        field_tail(art,-2,21,s->wing,white);
        break;
    case 16:
        bird_block(art,8,12,5,2,RGB(3,23,28));
        bird_block(art,8,16,3,2,ink);
        bird_block(art,11,17,3,1,white);
        break;
    case 17:
        field_tail(art,0,22,RGB(6,17,15),ink);
        bird_block(art,-2,23,3,1,ink);
        bird_block(art,-2,26,3,1,ink);
        bird_block(art,1,24,3,2,ink);
        break;
    case 18:
        bird_block(art,21,1,2,4,ink);
        bird_block(art,23,2,2,4,ink);
        bird_block(art,24,4,2,3,ink);
        bird_block(art,8,16,3,2,white);
        bird_block(art,11,16,2,1,white);
        break;
    case 19:
        field_tail(art,-6,13,RGB(13,10,11),ink);
        bird_block(art,6,14,4,3,white);
        bird_block(art,8,15,5,2,white);
        bird_block(art,6,25,7,1,s->feet);
        bird_block(art,13,24,4,1,s->feet);
        bird_block(art,16,26,6,1,s->feet);
        bird_block(art,22,24,5,1,s->feet);
        break;
    case 20:
        bird_block(art,7,17,3,1,ink);
        bird_block(art,6,18,4,1,ink);
        bird_block(art,12,23,1,4,s->feet);
        bird_block(art,21,23,1,4,s->feet);
        break;
    case 21:
        bird_block(art,8,14,4,1,amber);
        bird_block(art,9,15,5,1,RGB(30,24,6));
        bird_block(art,8,16,3,1,red);
        bird_block(art,10,17,4,1,red);
        break;
    case 22:
        bird_block(art,8,14,5,1,white);
        bird_block(art,10,16,5,1,white);
        bird_block(art,11,6,3,2,white);
        break;
    case 23:
        field_tail(art,-6,19,white,white);
        bird_block(art,-4,18,5,1,white);
        bird_block(art,1,17,5,1,white);
        bird_block(art,9,2,5,2,ink);
        bird_block(art,7,3,3,1,ink);
        for(int i=0;i<3;i++) {
            bird_block(art,7+i*3,14,1,2,s->edge);
            bird_block(art,8+i*3,16,1,2,s->edge);
        }
        break;
    case 30: /* Masked booby: black tail and a bold trailing edge. */
        bird_block(art,1,20,8,2,ink);
        bird_block(art,8,14,8,1,s->wing_light);
        bird_block(art,9,15,7,1,ink);
        break;
    case 31: /* Brown booby: the white belly band under the wing. */
        bird_block(art,10,17,8,2,white);
        break;
    case 32: /* Red-footed booby: dark tips on the folded wing. */
        bird_block(art,8,14,8,1,ink);
        bird_block(art,9,15,7,1,s->wing_light);
        break;
    case 33: /* Pale wing band and a short, shallow-forked dark tail. */
        field_tail(art,0,19,s->wing,s->edge);
        field_tail(art,0,22,s->wing,s->edge);
        bird_block(art,7,13,4,1,s->wing_light);
        bird_block(art,10,12,4,1,s->wing_light);
        break;
    case 34: /* Red-tailed tropicbird: two scarlet streamers trail. */
        field_tail(art,-6,18,red,red);
        field_tail(art,-4,21,red,red);
        bird_block(art,8,13,8,1,ink);
        break;
    case 35: /* White-tailed tropicbird: white streamers and barring. */
        field_tail(art,-6,19,white,white);
        bird_block(art,8,13,8,1,ink);
        bird_block(art,10,15,6,1,ink);
        break;
    case 36: /* Bonin petrel: the dark M across back and wings. */
        bird_block(art,4,13,5,1,ink);bird_block(art,7,12,4,1,ink);
        bird_block(art,9,11,4,1,ink);bird_block(art,10,14,4,1,ink);
        bird_block(art,7,15,4,1,ink);bird_block(art,4,16,5,1,ink);
        bird_block(art,-1,20,6,1,ink);
        break;
    case 37: /* Streaked shearwater: pale forehead streaks and belly. */
        bird_block(art,14,5,3,1,white);bird_block(art,15,6,3,1,white);
        bird_block(art,10,17,6,1,white);
        bird_block(art,8,14,6,1,s->wing_light);
        break;
    case 38: /* Bulwer's petrel: the pale diagonal bar on the wing. */
        bird_block(art,6,13,3,1,s->wing_light);
        bird_block(art,9,12,3,1,s->wing_light);
        bird_block(art,12,11,3,1,s->wing_light);
        break;
    }
}

/* Leave extra space in front of species with unusually long or curved bills. */
static void field_bill(Color *art,int id) {
    const Color dark=RGB(5,8,10),red=RGB(29,8,6),yellow=RGB(31,24,8);
    if(id==29 || id==13 || id==16 || id==17 || id==20) {
        for(int y=0;y<BIRD_H;y++) {
            Color *row=art+y*BIRD_W;
            for(int x=0;x<BIRD_W-3;x++) row[x]=row[x+3];
            for(int x=BIRD_W-3;x<BIRD_W;x++) row[x]=CLEAR_PIXEL;
        }
        if(id==13 || id==29) {
            bird_block(art,24,11,6,1,dark);
            bird_block(art,29,10,3,3,dark);
            bird_block(art,30,11,2,1,yellow);
        } else if(id==17) {
            bird_block(art,24,11,4,1,dark);
            bird_block(art,27,12,3,1,dark);
            bird_block(art,29,13,2,1,dark);
            bird_block(art,30,14,1,1,dark);
        } else {
            Color color=id==16?red:RGB(19,12,12);
            bird_block(art,24,10,4,3,color);
            bird_block(art,28,11,3,2,color);
            bird_block(art,31,11,1,1,color);
        }
        return;
    }
    Color color=dark;
    switch(id) {
    case 10: case 11: case 21: color=red; break;
    case 14: color=yellow; break;
    case 18: case 23: color=RGB(29,26,18); break;
    case 19: color=RGB(18,22,22); break;
    case 30: color=RGB(18,21,23); break;  /* blue-grey booby bill */
    case 31: color=RGB(30,23,7); break;   /* yellow booby bill */
    case 32: color=RGB(23,12,11); break;  /* reddish booby bill */
    case 34: color=red; break;   /* coral tropicbird dagger */
    case 35: color=RGB(30,23,8); break;   /* golden tropicbird bill */
    }
    bird_block(art,27,11,id==10||id==11?5:3,2,color);
    if(id==14) {
        bird_block(art,27,10,3,4,color);
        bird_block(art,30,11,2,2,color);
        bird_block(art,29,14,1,1,RGB(23,15,7));
    }
}
/* A floating spot-bill has a raised head, broad bill and a horizontal waterline. */
static void bird_pixels(Color *art,int id,int happy) {
    const BirdStyle *s=&bird_styles[id];
    const Color dark=RGB(5,8,10), ivory=RGB(31,30,26), gold=RGB(31,23,5);
    for(unsigned i=0;i<BIRD_W*BIRD_H;i++) art[i]=CLEAR_PIXEL;

    /* Small tucked tail; the wagtail keeps a visibly longer black-white tail. */
    bird_block(art,2,17,7,3,s->edge);
    bird_block(art,3,18,6,2,s->wing);
    if(id==2 || id==8) {
        if(id==8) { /* Extra canvas space keeps the long tail in the same tile. */
            bird_block(art,-6,19,12,1,s->edge);
            bird_block(art,-6,20,12,1,ivory);
            bird_block(art,0,21,6,1,s->edge);
        }
        bird_block(art,0,19,9,2,s->edge);
        bird_block(art,1,20,8,2,id==8?ivory:s->wing_light);
        bird_block(art,2,22,6,1,s->edge);
    }
    /* Tiny toes sit directly under the soft belly. */
    bird_block(art,12,22,1,3,s->edge);bird_block(art,21,22,1,3,s->edge);
    bird_block(art,11,24,3,1,s->feet);bird_block(art,20,24,3,1,s->feet);

    for(int v=2;v<=22;v++) for(int u=4;u<=28;u++) {
        if(!bird_inside(u,v)) continue;
        Color c=s->coat;
        if(v>=19 || u<=7) c=s->shade;
        if(v<=5 && u>=12 && u<=20) c=s->light;
        /* These are flat feather markings, never separate head shapes. */
        if(id==0) { /* Robin: one generous orange face-to-belly patch. */
            int dx=u-22,dy=v-12;
            if(dx*dx*81+dy*dy*64<64*81) c=v<15?RGB(31,15,8):RGB(28,11,6);
            if(v>=20 && u>=16) c=RGB(29,25,18);
        }
        if(id==1) { /* Bulbul: dark crown, bright nape, olive wing. */
            if(v<=9) c=dark;
            if(u>=10 && u<=15 && v>=5 && v<=10) c=ivory;
            if(u>=20 && v>=11 && v<=16) c=ivory;
        }
        if(id==2 && v<=7) c=RGB(21,23,23);
        if(id==5 && (v<=6 || (v<=9 && u<=18))) c=RGB(5,10,14);
        if(id==6) { /* Black kite: pale streaked head, dark shoulders, forked tail. */
            if(v<=6) c=RGB(24,20,15);
            if(v>=7 && v<=9 && u>=12 && u<=24) c=RGB(28,24,18);
            if(u>=22 && v>=6 && v<=12) c=RGB(12,9,6);
            if(v>=18 && u>=14) c=RGB(13,10,7);
        }
        if(id==8) { /* Peregrine: slate cap and back, pale throat, barred flanks. */
            if(v<=7) c=RGB(11,15,20);
            if(v>=8 && v<=12 && u>=18) c=RGB(29,29,27);
            if(v>=9 && v<=15 && u>=10 && u<=13) c=RGB(9,12,16);
            if(v>=16 && v<=20 && (u+v)%4==0) c=RGB(13,17,22);
        }
        if(id>=9) c=field_plumage(id,u,v,c);
        if(!bird_inside(u-1,v)||!bird_inside(u+1,v)||
           !bird_inside(u,v-1)||!bird_inside(u,v+1)) c=s->edge;
        art[v*BIRD_W+u+BIRD_PAD]=c;
    }
    /* Rounded tucked wing, with a short feather highlight. */
    for(int v=12;v<=19;v++) for(int u=7;u<=16;u++) {
        int dx=u-11,dy=v-15;
        if(dx*dx*16+dy*dy*25<=25*16) art[v*BIRD_W+u+BIRD_PAD]=s->wing;
    }
    bird_block(art,8,13,5,1,s->wing_light);
    bird_block(art,9,14,5,1,s->wing_light);
    if(id==0) bird_block(art,16,7,2,2,RGB(31,20,11));
    if(id==2) { /* Pearl collar, clear of the eye and wing. */
        bird_block(art,14,9,5,4,dark);
        bird_block(art,14,9,1,1,ivory);bird_block(art,17,9,1,1,ivory);
        bird_block(art,15,11,1,1,ivory);bird_block(art,18,11,1,1,ivory);
        bird_block(art,8,17,2,1,s->wing_light);bird_block(art,12,18,2,1,s->wing_light);
    }
    if(id==6) { /* a pale wing panel and a dark trailing edge */
        bird_block(art,8,14,3,1,s->wing_light);bird_block(art,7,15,4,1,s->wing_light);
        bird_block(art,8,18,4,1,s->edge);
    }
    if(id==4) { /* Egret crest, without a separate head or neck. */
        bird_block(art,10,1,2,2,s->edge);bird_block(art,11,1,1,2,ivory);
        bird_block(art,8,2,2,1,ivory);
    }
    if(id==5) {bird_block(art,7,6,2,1,ivory);bird_block(art,6,7,2,1,ivory);}
    if(id==6) bird_block(art,18,12,2,2,RGB(10,8,7));
    if(id==8) { /* barred flanks read as a falcon's fine chevrons */
        bird_block(art,9,16,6,1,s->wing_light);bird_block(art,10,18,5,1,RGB(14,18,23));
        bird_block(art,11,20,3,1,s->wing_light);
    }

    if(id>=9) field_marks(art,id,s);
    /* One bright eye in three-quarter profile. */
    if(id==7 || id==5) {
        Color ring=id==7?gold:RGB(25,10,9);
        bird_block(art,22,7,3,1,ring);bird_block(art,21,8,5,3,ring);
        bird_block(art,22,11,3,1,ring);
    }
    if(happy) {
        bird_block(art,22,9,1,1,RGB(2,4,6));bird_block(art,23,8,1,1,RGB(2,4,6));
        bird_block(art,24,9,1,1,RGB(2,4,6));
    } else {
        bird_block(art,22,8,3,3,RGB(2,4,6));
        bird_block(art,22,8,1,1,RGB(31,31,31));
        bird_block(art,24,10,1,1,RGB(14,17,18));
    }
    if(id==0 || id==2 || id==6) bird_block(art,24,13,2,1,RGB(29,18,15));
    /* Compact bills preserve their species colours. */
    if(id>=9) { field_bill(art,id); return; }
    Color bill=id==0?RGB(26,17,9):(id==7?gold:dark);
    if(id==6||id==8||id==22||id==25) {          /* raptors wear a hooked gold bill */
        bird_block(art,27,10,3,2,RGB(31,26,6));
        bird_block(art,30,11,1,1,RGB(31,26,6));
        bird_block(art,29,12,1,1,RGB(12,9,6));
        return;
    }
    bird_block(art,28,11,3,2,bill);bird_block(art,28,13,2,1,s->edge);
    if(id==7) bird_block(art,28,11,2,1,RGB(31,28,13));

}
static void bird_flight_pixels(Color *art,unsigned id,int pose) {
    const BirdStyle *s=&bird_styles[id];
    bird_pixels(art,(int)id,0);
    for(int y=23;y<BIRD_H;y++) for(int x=0;x<BIRD_W;x++) art[y*BIRD_W+x]=CLEAR_PIXEL;
    for(int feather=0;feather<15;feather++) {
        int x=12-feather, y=pose?12+feather/2:12-feather;
        int depth=1+(14-feather)/3;
        bird_block(art,x,y,2,depth+1,s->edge);
        bird_block(art,x,y+1,2,depth,s->wing);
        if(feather<10) bird_block(art,x,y+1,1,1,s->wing_light);
    }
}
static void bird(int id,int x,int y,int tiny) {
    Color art[BIRD_W*BIRD_H];int scale=tiny?1:2;
    bird_pixels(art,id,0);
    for(int v=0;v<BIRD_H;v++) for(int u=0;u<BIRD_W;u++) {
        Color c=art[v*BIRD_W+u];
        if(c==CLEAR_PIXEL) continue;
        int px=x+(u-16-BIRD_PAD)*scale,py=y+(v-13)*scale;
        pixel(px,py,c);
        if(!tiny) {pixel(px+1,py,c);pixel(px,py+1,c);pixel(px+1,py+1,c);}
    }
}
#undef BIRD_W
#undef BIRD_H
#undef BIRD_PAD
#undef CLEAR_PIXEL
