/* Included before game.c by layout.py. Measure the ink boxes, not English string lengths. */
#include <stdio.h>
#include <string.h>
static unsigned char occupied[240*160];
static int pages, bad, seen_possible, completion, local_only, trips, score_ok, warnings;
static char label[48];
static int numerator,denominator,denoms,guide_keys,short_tip,alert_keys;
static int gray(unsigned color){
    return (int)(((color&31)*5+((color>>5)&31)*9+((color>>10)&31)*2)>>4);
}
static void page(const char *name,int i){
    memset(occupied,0,sizeof occupied);
    snprintf(label,sizeof label,"%s-%d",name,i);
    ++pages;
}
static void probe(int x,int y,const char *s,int scale){
    if(y==98 && x==63)numerator=s[0]-'0';
    if(y==98 && x==77)denominator=s[0]-'0';
    if(y==151 && strstr(s,"B ATLAS") && strstr(s,"ENTER VIEW"))guide_keys++;
    if(y==151 && strstr(s,"B BACK"))short_tip++;
    if(y==100 && !strcmp(s,"BADGE"))alert_keys++;
    if(strstr(s,"BEHAVIOR") || strstr(s,"POSES"))seen_possible++;
    if(strstr(s,"EXHIBITION COMPLETE"))completion++;
    if(strstr(s,"LIAONING"))local_only++;
    if(strstr(s,"EXPEDITION IS COMPLETE"))trips++;
    if(scale==2 && !strcmp(s,"2047"))score_ok++;
    int hit=0,clip=0;
    for(const char *p=s;*p;++p,x+=6*scale)if(*p!=' '){
        for(int i=x;i<x+5*scale;i++)for(int j=y;j<y+7*scale;j++){
            if(i<0||i>=240||j<0||j>=160){clip=1;continue;}
            if(occupied[j*240+i])hit=1;
            occupied[j*240+i]=1;
        }
    }
    if(hit || clip){
        if(warnings++<20)fprintf(stderr,"%s %s [%s] y=%d\n",label,clip?"clipped":"overlap",s,y);
        ++bad;
    }
}
