/* Included between the original native text rasterizer and its callers.
   Only emits desktop QA data. Never linked into the cartridge. */
static FILE *vision_frames,*vision_index,*vision_strings,*vision_final;
static unsigned char font_mask[256][7][5];
static unsigned hist[32768], touched_bg[32768];
static int vision_started;
typedef struct {
    int clip;
    unsigned color,len,start;
} TextRun;
static TextRun run[512];
static int nr, written, painted[240*160*8];
static FILE *report_open(const char *name) {
    FILE *f=fopen(name,"wb"); if(!f) {perror(name);exit(2);} return f;
}
static void vision_init(void) {
    FILE *font=report_open("font.bin");
    for(unsigned n=1;n<256;n++) {
        char sample[2]={(char)n,0};
        memset(preview_pixels,0,sizeof preview_pixels);
        vision_raw(0,0,sample,1,1);
        for(int y=0;y<7;y++)for(int x=0;x<5;x++)
            font_mask[n][y][x]=preview_pixels[y*240+x]!=0;
    }
    fwrite(font_mask,1,sizeof font_mask,font);fclose(font);
    memset(preview_pixels,0,sizeof preview_pixels);
    vision_frames=report_open("frames.bin");
    vision_index=report_open("index.tsv");
    vision_final=report_open("final.tsv");
    vision_strings=report_open("text.tsv");
    vision_started=1;
}
/* Snapshot the state at page entry. Test loops set up the next state
   before passing control to page(), ahead of our previous-frame flush. */
static void vision_index_page(void) {
    unsigned i=game_state.album_cursor;
    fprintf(vision_index,"%d\t%s\t%u\t%u\t%u\t%u\t%u\t%u\t%u\t%u\n",pages,label,
        game_state.bond_choice,game_state.friends[game_state.map_book<12?game_state.map_book:0],
        i<39?behavior_possible(i):0,i<39?game_state.behavior[i]:0,game_state.book_region,
        game_state.request_done,game_state.hide_found,game_state.phase);
}
static void vision_end(void) {
    if(!vision_started || !pages)return;
    if(fwrite(preview_pixels,1,sizeof preview_pixels,vision_frames)!=sizeof preview_pixels)_Exit(3);
    for(int j=0;j<nr;j++){
        TextRun *t=&run[j];unsigned changed=0;
        for(unsigned k=t->start;k<t->start+t->len;k++)
            if((preview_pixels[painted[k]]&32767)!=t->color) changed++;
        fprintf(vision_final,"%d\t%u\n",t->clip,changed);
    }
    nr=written=0;
}
static void text(int x,int y,const char *s,Color c,int scale) {
    probe(x,y,s,scale);
    if(!vision_started||nr>=512||scale<1)exit(4);
    TextRun *t=&run[nr++];t->start=written;t->color=c&32767;t->clip=0;
    int xx=x,ntouched=0;
    for(const unsigned char *p=(const unsigned char*)s;*p;p++,xx+=6*scale){
        for(int r=0;r<7;r++)for(int u=0;u<5;u++){
            if(!font_mask[*p][r][u])continue;
            for(int a=0;a<scale;a++)for(int b=0;b<scale;b++){
                int X=xx+u*scale+a,Y=y+r*scale+b;
                if((unsigned)X>=240||(unsigned)Y>=160){ t->clip++;continue;}
                int index=Y*240+X;
                if(written>=(int)(sizeof painted/sizeof painted[0]))exit(5);
                painted[written++]=index;
                unsigned bg=preview_pixels[index]&32767;
                if(!hist[bg]++)touched_bg[ntouched++]=bg;
            }
        }
    }
    t->len=written-t->start;
    fprintf(vision_strings,"%d\t%d\t%d\t%d\t%u\t",pages,x,y,scale,t->color);
    for(const unsigned char *p=(const unsigned char*)s;*p;p++)fprintf(vision_strings,"%02x",*p);
    fputc('\t',vision_strings);
    for(int n=0;n<ntouched;n++) {
        unsigned bg=touched_bg[n];fprintf(vision_strings,"%u:%u,",bg,hist[bg]);hist[bg]=0;
    }
    fputc('\n',vision_strings);
    vision_raw(x,y,s,c,scale);
}
