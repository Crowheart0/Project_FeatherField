/* Pixel landscapes for the twelve provincial routes and the pelagic run.
 * Each silhouette is a measured height at 16-pixel intervals left to right. */
static void land_ridge(const uint8_t heights[16], int bottom, Color color) {
    uint8_t skyline[120];
    int lo=bottom,hi=16;
    for(int section=0;section<15;section++){
        int a=heights[section],delta=(int)heights[section+1]-a;
        for(int u=0;u<16;u+=2){
            int top=a+(delta*u>>4);
            skyline[section*8+u/2]=(uint8_t)top;
            if(top<lo)lo=top;
            if(top>hi)hi=top;
        }
    }
    if(hi<bottom) rect(0,hi,240,bottom-hi+1,color);
    for(int y=lo;y<=hi && y<=bottom;y++){
        int run=-1;
        for(int i=0;i<=120;i++) {
            int inside=i<120 && skyline[i]<=y;
            if(inside && run<0) run=i;
            if(!inside && run>=0) {rect(run*2,y,(i-run)*2,1,color);run=-1;}
        }
    }
}
static void land_sky(Color sky,Color horizon,Color ground,int y) {
    rect(0,16,240,y-16,sky);rect(0,y-7,240,7,horizon);rect(0,y,240,118-y,ground);
}
static void land_cloud(int x,int y,int w,Color light) {
    rect(x+3,y-1,w-5,1,light);rect(x+8,y-2,w-14,1,light);rect(x,y,w,1,light);
}
static void land_ripples(int x,int y,int w,int h,Color color) {
    unsigned random=71;
    for(int i=0;i<w*h/150;i++){
        random=random*1664525u+1013904223u;
        int px=x+(((random>>24)*w)>>8),py=y+((((random>>16)&255)*h)>>8);
        rect(px,py,2+(int)((random>>12)&3),1,color);
    }
}
static void land_flock(int x,int y,int count,Color c){
    for(int i=0;i<count;i++){
        int px=x+6*i,py=y+(i<3?i:5-i)*2;
        pixel(px,py,c);pixel(px+1,py+1,c);pixel(px+2,py,c);
    }
}
static void land_reeds(int x,int y,int size,Color dark,Color plume){
    for(int j=0;j<7;j++){
        int stalk=x+2*j,top=y-size+(j*3)%6;
        line(stalk,y,stalk+1,top,dark);line(stalk-1,y-1,stalk-3,top+3,dark);
        rect(stalk+1,top-2,1,3,plume);
    }
}
static void land_pine(int x,int y,int size,Color shade,Color leaf,Color snow) {
    rect(x-1,y-6,3,6,shade);
    for(int k=1;k<=3;k++){
        int top=y-size+(k-1)*(size/5),wide=(size*k)/10;
        for(int h=0;h<=wide;h++){
            rect(x-h,top+h,h*2+1,1,shade);
            rect(x-h,top+h,h+1,1,h<2?snow:leaf);
        }
    }
}
static void land_crane(int x,int y,Color wing){
    rect(x,y,6,3,wing);rect(x+5,y-2,1,4,wing);rect(x+5,y-3,3,1,wing);
    pixel(x+5,y-4,RGB(24,8,6));rect(x+7,y-3,3,1,INK);rect(x-2,y,3,2,INK);
    rect(x+2,y+3,1,4,INK);line(x+4,y+3,x+6,y+6,INK);
}
static void land_shanghai(void) {
    /* Dongtan: a dawn over the sea wall, wind turbines far out on the
       horizon, mud ribbons and reed beds below the boardwalk. */
    Color fog=RGB(21,25,24),harbor=RGB(12,21,22),stone=RGB(23,23,20);
    land_sky(RGB(23,27,26),fog,harbor,55);
    land_cloud(8,24,39,RGB(28,29,25));land_cloud(156,22,48,RGB(27,29,26));
    for(int i=0;i<4;i++) {
        int x=26+i*52;
        rect(x,25,2,15,RGB(22,23,21));rect(x-1,26,4,1,RGB(26,27,24));
        line(x,26,x-5,21,RGB(22,23,21));line(x,26,x+5,21,RGB(22,23,21));
        line(x,26,x,19,RGB(22,23,21));
    }
    /* The sea wall carries the top walk; the flats open south of it. */
    rect(0,50,240,3,stone);rect(0,53,240,2,RGB(13,16,15));
    land_ripples(0,56,238,42,RGB(16,24,23));
    /* Mud ribbons and tidal channels of the low tide. */
    land_ripples(0,94,238,10,RGB(14,20,20));
    for(int i=0;i<6;i++) {
        rect(i*44,100,36,3,RGB(17,15,11));
        rect(i*44+8,103,27,2,RGB(21,18,12));
        rect(i*44+16,97,20,2,RGB(15,14,11));
    }
    /* Reed beds frame the lower stretch of the walk. */
    for(int i=0;i<5;i++) {
        land_reeds(i*14-6,113+(i*3)%6,12,RGB(13,19,12),RGB(24,24,15));
        land_reeds(i*14-2,109+(i*5)%7,10,RGB(13,19,12),RGB(28,23,13));
    }
    for(int i=0;i<4;i++) land_reeds(196+i*11,112+(i*4)%8,11,RGB(13,19,12),RGB(24,24,15));
    /* Waders picking through the exposed mud. */
    land_crane(40,93,PAPER);land_crane(64,97,WHITE);land_crane(150,101,PAPER);
    land_crane(118,95,WHITE);
    map_boat(200,72); /* one small boat waits offshore */
    land_flock(60,24,5,RGB(12,16,16));
}
static void land_zhejiang(void) {
    static const uint8_t peaks[]={43,38,34,39,47,44,35,27,24,32,37,42,38,30,25,33};
    static const uint8_t garden[]={52,47,43,44,48,57,65,72,74,71,65,57,51,47,48,51};
    land_sky(RGB(23,28,24),RGB(27,29,24),RGB(22,25,15),56);
    land_ridge(peaks,71,RGB(13,21,16));
    /* Contours of terraced tea rows follow a valley, with light picking out
     * the top edge of each hedge. */
    for(int j=0;j<8;j++){
        uint8_t edge[16];
        for(int i=0;i<16;i++) edge[i]=garden[i]+j*9;
        land_ridge(edge,118,RGB(12,18,10));
        for(int i=0;i<16;i++) edge[i]+=2;
        land_ridge(edge,118,RGB(16+(j&1),22,11));
        for(int i=0;i<16;i++) edge[i]+=3;
        land_ridge(edge,118,RGB(23,26,14));
    }
    map_house(24,51,27,0);map_pagoda(196,61);map_tree(61,54,0);map_tree(12,94,0);
    land_cloud(88,24,33,RGB(29,30,26));
}
static void land_jiangsu(void) {
    static const uint8_t tidal[]={80,77,71,69,67,71,75,74,67,61,58,56,57,53,46,41};
    land_sky(RGB(29,25,18),RGB(30,27,20),RGB(17,24,24),44);
    rect(38,22,16,13,RGB(31,29,19));rect(35,25,22,7,RGB(31,29,19));
    land_ripples(0,47,238,65,RGB(22,27,24));
    land_ridge(tidal,118,RGB(19,18,11));
    for(int i=0;i<16;i++){
        land_reeds(i*16-6,tidal[i]+6,11,RGB(17,17,10),RGB(29,24,13));
        land_reeds(i*16-3,112-(i*3)%8,12,RGB(17,19,11),RGB(28,24,13));
    }
    map_watchtower(205,71);land_crane(83,95,PAPER);land_crane(106,88,WHITE);
    land_flock(122,26,7,RGB(11,15,15));
}
static void land_tulou(int x,int y,int w) {
    Color masonry=RGB(27,21,14),brick=RGB(21,15,11),tile=RGB(11,13,13);
    rect(x+5,y-23,w-10,24,brick);rect(x,y-19,w,17,brick);
    rect(x+4,y-21,w-8,20,masonry);rect(x+8,y-1,w-16,3,brick);
    rect(x+6,y-28,w-12,9,tile);rect(x+2,y-25,w-4,7,tile);rect(x,y-22,w,5,tile);
    rect(x+8,y-25,w-16,4,RGB(16,17,15));rect(x+16,y-24,w-32,4,brick);
    rect(x+18,y-23,w-36,2,RGB(30,23,14));rect(x+4,y-17,w-8,1,RGB(17,14,11));
    for(int u=7;u<w-5;u+=6){rect(x+u,y-14,2,3,tile);rect(x+u,y-8,2,3,tile);}
    rect(x+w/2-3,y-8,6,10,tile);rect(x+w/2-4,y-9,8,2,brick);
}
static void land_fujian(void) {
    static const uint8_t coast[]={58,58,56,54,50,46,42,43,48,57,64,68,74,78,82,83};
    land_sky(RGB(20,26,26),RGB(25,28,24),RGB(12,22,24),39);
    land_ripples(0,42,238,70,RGB(19,26,25));land_ridge(coast,118,RGB(26,24,16));
    for(int x=0;x<8;x++) map_tree(x*13,48+(x*5)%8,0);
    land_tulou(10,84,62);land_tulou(77,106,47);
    land_reeds(177,111,11,RGB(13,21,12),RGB(25,25,15));
    map_boat(165,40);land_flock(180,25,6,RGB(12,15,15));
    for(int j=0;j<4;j++) {rect(170+j*14,85+j*3,7,2,RGB(18,19,17));rect(172+j*14,84+j*3,4,1,PAPER);}
}
static void land_stilt(int x,int y,int w) {
    for(int i=1;i<w-1;i+=6) {rect(x+i,y-10,2,12,RGB(12,12,10));rect(x+i+2,y-8,1,9,RGB(22,18,13));}
    map_house(x,y-10,w,1);rect(x-2,y-10,w+5,3,RGB(15,13,10));
}
static void land_jiangxi(void){
    static const uint8_t far[]={44,41,42,46,45,44,41,37,36,39,42,44,45,42,37,39};
    static const uint8_t bank[]={87,82,80,84,92,99,106,109,112,113,110,108,107,105,100,97};
    land_sky(RGB(20,25,29),RGB(25,28,29),RGB(11,20,25),46);
    land_ridge(far,48,RGB(15,21,23));land_ripples(0,50,238,60,RGB(18,25,27));
    land_ridge(bank,118,RGB(21,23,15));
    land_stilt(164,65,31);land_stilt(194,71,25);land_stilt(219,73,22);
    map_boat(70,56);map_boat(121,76);
    for(int i=0;i<5;i++) land_reeds(i*13-4,109+(i*3)%5,12,RGB(13,19,12),RGB(24,24,15));
    land_flock(71,25,5,RGB(11,15,19));
}
static void land_rock(int x,int base,int width,int height,int warm) {
    Color side=warm?RGB(16,10,11):RGB(10,18,16);
    Color face=warm?RGB(24,14,12):RGB(17,22,17);
    Color sun=warm?RGB(29,19,13):RGB(23,25,18);
    rect(x+3,base-height,width-7,height,side);rect(x,base-height+3,width-2,height-3,side);
    rect(x+3,base-height+2,width-6,3,sun);rect(x+2,base-height+5,width-8,height-5,face);
    for(int j=8;j<height-3;j+=6) {rect(x+1+(j&3),base-height+j,width/2,2,side);rect(x+3,base-height+j+2,width/3,1,sun);}
}
static void land_hunan(void){
    static const uint8_t gorge[]={48,52,63,72,80,89,92,88,83,77,69,62,58,52,47,44};
    land_sky(RGB(28,23,20),RGB(30,25,18),RGB(10,20,20),45);
    land_ripples(0,47,238,69,RGB(24,28,24));
    land_ridge(gorge,118,RGB(23,15,12));
    for(int i=0;i<5;i++) land_rock(i*15-6,64+(i*6)%12,18,27+(i*7)%22,1);
    land_rock(174,65,28,41,1);land_rock(199,69,22,36,1);land_rock(220,77,26,43,1);
    for(int i=0;i<5;i++) {
        int x=74+i*16,y=64+(i*7)%15;
        rect(x,y,11,2,RGB(24,29,27));rect(x+5,y-2,6,2,RGB(15,17,15));rect(x+9,y+2,7,1,WHITE);
    }
    map_bamboo(8,111);land_rock(202,113,31,22,1);land_flock(105,25,4,RGB(17,13,14));
}
static void land_culms(int x,int bottom,int height,int n,Color stem,Color joint,Color leaf) {
    for(int i=0;i<n;i++){
        int bx=x+i*6,y=bottom-height+(i*7)%11;
        rect(bx,y,3,bottom-y,stem);rect(bx,y,1,bottom-y,joint);
        for(int h=y+5;h<bottom-2;h+=11) {
            rect(bx-1,h,4,1,joint);line(bx+1,h,bx-5,h-5,stem);
            line(bx-5,h-5,bx-10,h-6,leaf);line(bx-5,h-5,bx-9,h-9,leaf);
            line(bx+2,h-2,bx+8,h-6,stem);line(bx+6,h-5,bx+12,h-5,leaf);
            line(bx+8,h-6,bx+10,h-11,leaf);
        }
    }
}
static void land_sichuan(void){
    static const uint8_t gulch[]={37,38,41,45,54,59,65,68,66,60,52,48,42,39,40,42};
    static const uint8_t turf[]={69,68,67,74,82,93,98,97,94,89,84,79,78,82,87,93};
    land_sky(RGB(14,21,20),RGB(21,26,22),RGB(12,18,13),64);
    land_ridge(gulch,90,RGB(12,18,15));
    for(int i=0;i<5;i++) land_culms(i*46+4,68+(i*3)%9,45,4,RGB(11,18,13),RGB(14,21,15),RGB(12,19,13));
    rect(0,75,240,14,RGB(20,25,21));land_cloud(81,71,58,RGB(23,27,23));
    land_ridge(turf,118,RGB(13,19,12));land_culms(4,116,68,4,RGB(7,15,11),RGB(17,23,14),RGB(10,18,11));
    land_culms(195,117,73,6,RGB(6,14,11),RGB(16,22,14),RGB(9,17,12));
    map_bamboo(146,99);map_house(59,65,22,1);
}
static void land_yunnan(void){
    static const uint8_t snow[]={45,37,40,30,20,33,26,18,27,35,30,24,31,27,34,39};
    static const uint8_t shadow[]={45,42,45,35,27,39,34,26,32,40,36,30,37,32,38,43};
    static const uint8_t lake[]={62,60,56,54,52,51,54,57,57,53,50,53,55,54,58,59};
    static const uint8_t flowers[]={83,86,90,100,104,105,104,94,87,81,77,80,87,93,95,92};
    land_sky(RGB(21,24,29),RGB(28,27,26),RGB(26,22,16),56);
    land_ridge(snow,55,RGB(29,29,28));land_ridge(shadow,57,RGB(15,18,23));
    land_ridge(lake,118,RGB(13,22,25));land_ripples(0,61,238,23,RGB(20,26,26));
    land_ridge(flowers,118,RGB(22,20,15));
    for(int i=0;i<16;i++) {
        for(int j=0;j<4;j++) {
            int x=i*16+(j*7)%15,y=flowers[i]+3+j*4;
            rect(x,y,3,1,RGB(27,17,20));pixel(x+1,y-1,RGB(31,24,22));
        }
    }
    map_boat(92,58);land_flock(149,40,6,RGB(11,14,17));
    map_house(207,57,20,1);land_reeds(11,104,12,RGB(18,18,12),RGB(28,23,13));
}
static void land_karst(int x,int y,int w,int h,Color shade,Color sun) {
    /* Limestone towers taper to uneven shoulders and a narrow grassy cap. */
    for(int j=0;j<h;j++){
        int inset=j<6?7-j:(j<14?2:0);
        rect(x+inset,y+j,w-2*inset,1,shade);
        rect(x+inset,y+j,(w/2)-inset,1,j<3?RGB(15,21,14):sun);
    }
    line(x+w/2,y+8,x+w/2-3,y+h-5,RGB(12,18,16));
    line(x+4,y+18,x+3,y+h-2,RGB(21,24,18));
}
static void land_guizhou(void){
    land_sky(RGB(19,25,24),RGB(24,28,25),RGB(14,21,15),61);
    for(int i=0;i<10;i++){
        int x=i*25-5,h=19+(i*11)%23;land_karst(x,65-h,23,h,RGB(14,20,18),RGB(19,23,20));
    }
    land_karst(-5,26,35,55,RGB(9,16,15),RGB(15,21,17));land_karst(26,37,27,46,RGB(11,18,16),RGB(18,22,18));
    land_karst(164,25,33,61,RGB(11,17,16),RGB(16,21,18));land_karst(196,32,44,56,RGB(9,16,14),RGB(15,20,16));
    /* Huangguoshu-inspired stepped cataract and plunge pool. */
    rect(61,58,79,24,RGB(12,17,16));rect(60,58,82,3,RGB(23,27,23));
    for(int i=0;i<13;i++){int x=62+i*6;rect(x,60,4,24+(i*3)%7,RGB(23,28,27));rect(x+1,61,2,20+(i*3)%7,WHITE);}
    rect(54,88,102,10,RGB(12,21,21));rect(65,83,77,7,RGB(22,27,25));rect(74,84,61,3,WHITE);
    land_ripples(57,90,93,8,RGB(23,27,24));map_bamboo(12,115);map_tree(214,110,1);
}
static void land_birch(int x,int y,int h) {
    Color bark=RGB(27,28,26),shade=RGB(15,18,20),tips=RGB(12,16,19);
    rect(x,y-h,4,h,shade);rect(x+1,y-h,3,h,bark);
    for(int j=5;j<h-2;j+=7){rect(x+(j&1),y-j,2,1,tips);pixel(x+3,y-j-2,shade);}
    line(x+1,y-8,x-6,y-18,shade);line(x-6,y-18,x-9,y-19,tips);
    line(x+2,y-h+14,x+10,y-h+5,shade);line(x+10,y-h+5,x+11,y-h,tips);
    line(x+2,y-h+9,x-4,y-h+2,shade);line(x-4,y-h+2,x-8,y-h+1,tips);
    rect(x-4,y,11,1,RGB(22,25,27));
}
static void land_heilongjiang(void){
    static const uint8_t snowbank[]={60,61,65,68,67,65,62,59,55,52,54,57,53,51,52,54};
    land_sky(RGB(21,25,29),RGB(26,28,30),RGB(24,28,29),55);
    for(int i=0;i<18;i++) land_pine(i*14,55+(i*5)%7,21+(i*7)%12,RGB(15,20,23),RGB(19,23,24),PAPER);
    land_ridge(snowbank,118,RGB(29,30,30));land_ripples(0,70,239,45,RGB(25,27,28));
    for(int i=0;i<4;i++) land_birch(8+i*13,91+(i*6)%12,46+(i*7)%12);
    land_birch(211,104,54);land_birch(229,108,63);
    map_house(158,64,24,1);rect(159,51,21,2,WHITE);rect(163,47,13,2,WHITE);
    for(int i=0;i<8;i++) {int x=109+i*3,y=91-i*2;pixel(x,y,RGB(17,20,22));pixel(x+1,y+1,RGB(17,20,22));}
}
static void land_jilin(void){
    static const uint8_t rim[]={44,37,33,31,36,43,49,52,50,46,39,32,26,24,28,32};
    static const uint8_t rimfoot[]={66,59,53,50,51,54,57,59,58,55,50,46,44,45,49,54};
    static const uint8_t front[]={69,75,87,94,101,108,110,109,102,93,87,79,74,69,66,67};
    land_sky(RGB(17,23,28),RGB(24,26,28),RGB(10,16,22),62);
    land_ridge(rim,75,RGB(24,26,27));
    uint8_t rock[16];for(int i=0;i<16;i++)rock[i]=rim[i]+3+(i&3);
    land_ridge(rock,77,RGB(14,17,22));land_ridge(rimfoot,118,RGB(10,17,24));
    land_ripples(0,63,235,39,RGB(16,22,27));land_ridge(front,118,RGB(16,17,18));
    for(int j=0;j<15;j++){int x=j*16+2,y=front[j]+4;rect(x,y,7,2,RGB(22,23,23));rect(x+3,y-1,4,1,RGB(28,28,26));}
    land_cloud(4,24,38,RGB(29,29,27));land_cloud(75,26,52,RGB(25,27,29));land_pine(226,105,28,RGB(8,13,15),RGB(13,18,16),RGB(26,27,25));
}
static void land_liaoning(void){
    static const uint8_t beach[]={70,66,64,64,70,76,84,85,82,76,70,63,57,58,60,65};
    static const uint8_t creek[]={89,86,84,82,82,87,90,92,93,88,86,82,78,76,77,79};
    land_sky(RGB(25,16,21),RGB(30,21,19),RGB(22,19,22),49);
    rect(161,20,20,20,RGB(31,25,16));rect(157,24,28,12,RGB(31,25,16));
    rect(151,34,41,2,RGB(29,21,20));rect(0,47,240,2,RGB(15,17,19));
    land_ripples(0,52,238,48,RGB(28,22,20));
    land_ridge(beach,118,RGB(24,11,14));land_ridge(creek,118,RGB(17,16,20));
    uint8_t bank[16];for(int i=0;i<16;i++)bank[i]=creek[i]+4;
    land_ridge(bank,118,RGB(21,9,13));
    for(int j=0;j<16;j++){
        int x=16*j,y=beach[j]+4;land_reeds(x,y,6,RGB(22,10,13),RGB(29,15,15));
        land_reeds(x+3,112-(j*3)%8,7,RGB(19,9,13),RGB(28,13,16));
    }
    map_watchtower(212,68);land_flock(49,25,6,RGB(9,12,15));land_flock(79,34,4,RGB(10,13,15));
}
static void land_sea(void){
    /* Open water around the deck: dawn sky, long swells and a distant islet. */
    land_sky(RGB(19,25,31),RGB(27,27,26),RGB(13,22,28),52);
    land_cloud(10,20,44,RGB(27,28,27));land_cloud(160,24,50,RGB(24,27,28));
    rect(0,50,240,2,RGB(17,24,28));
    land_ripples(0,54,238,62,RGB(13,20,26));
    for(int i=0;i<10;i++){
        int x=(i*27+11)%232,y=56+(i*9)%52;
        rect(x,y,12+(i*5)%14,1,RGB(22,28,31));
    }
    land_flock(30,28,5,RGB(9,12,14));land_flock(200,24,4,RGB(8,11,13));
    /* A rocky islet off the starboard rail. */
    land_rock(228,64,16,18,0);
    for(int i=0;i<5;i++) {pixel(224+i*3,60,WHITE);pixel(226+i*3,58,WHITE);}
    map_boat(18,66);
    map_boat(98,94);
}
static void land_paint(unsigned province) {
    switch(province){
    case 0:land_shanghai();break;
    case 1:land_zhejiang();break;
    case 2:land_jiangsu();break;
    case 3:land_fujian();break;
    case 4:land_jiangxi();break;
    case 5:land_hunan();break;
    case 6:land_sichuan();break;
    case 7:land_yunnan();break;
    case 8:land_guizhou();break;
    case 9:land_heilongjiang();break;
    case 10:land_jilin();break;
    case 11:land_liaoning();break;
    default:land_sea();break;
    }
}
