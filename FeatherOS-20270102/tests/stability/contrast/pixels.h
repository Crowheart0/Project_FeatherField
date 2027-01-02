/* Native QA only. Re-run the same rendering loop in three separate processes.
   normal: actual final frame, silent: final composite with all type suppressed,
   tagged: actual rasterizer, but with a distinct ownership tag for each string. */
enum { NORMAL, SILENT, TAGGED, SIZE=240*160, BASE=0x8000, LIMIT=512 };
static int variant, count;
static FILE *normal, *silent, *metrics, *events, *labels;
static Color full[SIZE], below[SIZE];
struct Distribution { unsigned n; Color bins[128]; unsigned samples[128]; };
struct Ink {
    int x,y,w,h;
    unsigned declared, painted, visible;
    struct Distribution paper, edge;
};
static struct Ink ink[LIMIT+1];
static FILE *open_file(const char *path, const char *flags){
    FILE *f=fopen(path,flags);
    if(!f){perror(path);exit(19);}
    return f;
}
static void launch(const char *name){
    if(!strcmp(name,"normal")){
        normal=open_file("normal.raw","wb");
        labels=open_file("pages.tsv","w");
    }else if(!strcmp(name,"silent")){
        variant=SILENT;
        silent=open_file("silent.raw","wb");
    }else if(!strcmp(name,"tagged")){
        variant=TAGGED;
        normal=open_file("normal.raw","rb");
        silent=open_file("silent.raw","rb");
        metrics=open_file("pixels.tsv","w");
    }else exit(20);
    events=open_file(name,"w");
    atexit(close_page);
}
static void add_color(struct Distribution *d, Color c){
    unsigned i=0;
    for(;i<d->n;i++)if(d->bins[i]==c)break;
    if(i>=128) exit(21);
    if(i==d->n){d->bins[d->n++]=c;d->samples[i]=0;}
    d->samples[i]++;
}
static void dump_colors(struct Distribution *d){
    fputc('\t',metrics);
    for(unsigned i=0;i<d->n;i++)fprintf(metrics,"%u:%u,",d->bins[i],d->samples[i]);
}
static void neighbor(struct Ink *r,int pos){
    if(preview_pixels[pos]<BASE) add_color(&r->edge,full[pos]);
}
static void close_page(void){
    if(!pages)return;
    if(variant==NORMAL){
        if(fwrite(preview_pixels,sizeof(Color),SIZE,normal)!=SIZE)_Exit(22);
    }else if(variant==SILENT){
        if(fwrite(preview_pixels,sizeof(Color),SIZE,silent)!=SIZE)_Exit(23);
    }else{
        if(fread(full,sizeof(Color),SIZE,normal)!=SIZE ||
           fread(below,sizeof(Color),SIZE,silent)!=SIZE)_Exit(24);
        for(int i=0;i<SIZE;i++){
            Color owner=preview_pixels[i];
            if(owner<BASE){
                if(owner!=full[i] || owner!=below[i])_Exit(25);
                continue;
            }
            /* Persistent type from a previous frame is outside this frame's calls. */
            if(owner==BASE)continue;
            unsigned id=owner-BASE;
            if(id>(unsigned)count)_Exit(26);
            struct Ink *r=ink+id;
            if(full[i]!=r->declared || below[i]>=BASE)_Exit(27);
            r->visible++;add_color(&r->paper,below[i]);
            int x=i%240, y=i/240;
            if(x<r->x || x>=r->x+r->w || y<r->y || y>=r->y+r->h)_Exit(28);
            if(x)neighbor(r,i-1);
            if(x<239)neighbor(r,i+1);
            if(y)neighbor(r,i-240);
            if(y<159)neighbor(r,i+240);
        }
        for(int k=1;k<=count;k++){
            struct Ink *r=ink+k;
            fprintf(metrics,"%d\t%d\t%u\t%u",pages,k,r->painted,r->visible);
            dump_colors(&r->paper);dump_colors(&r->edge);fputc('\n',metrics);
        }
        for(int i=0;i<SIZE;i++)if(preview_pixels[i]>=BASE)preview_pixels[i]=BASE;
    }
    count=0;
}
static void start_page(void){
    if(variant==NORMAL)
        fprintf(labels,"%d\t%s\t%u\t%u\t%u\t%u\t%u\n",pages,label,game_state.phase,
            game_state.map_book,game_state.bond_choice,game_state.friends[0],game_state.menu_row);
}
static void text(int x,int y,const char *s,Color c,int scale){
    probe(x,y,s,scale);
    if(++count>LIMIT || !pages || c>=BASE || scale<=0)exit(29);
    fprintf(events,"%d\t%d\t%d\t%d\t%d\t%u\t",pages,count,x,y,scale,c);
    for(const unsigned char *p=(const unsigned char *)s;*p;p++)fprintf(events,"%02x",*p);
    fputc('\n',events);
    if(variant==SILENT)return;
    if(variant==NORMAL){real_text(x,y,s,c,scale);return;}
    Color id=BASE+count;
    struct Ink *r=ink+count;
    *r=(struct Ink){.x=x,.y=y,.w=(int)strlen(s)*6*scale,.h=7*scale,.declared=c};
    real_text(x,y,s,id,scale);
    for(int j=y;j<y+r->h;j++)for(int i=x;i<x+r->w;i++){
        if((unsigned)i<240 && (unsigned)j<160 && preview_pixels[240*j+i]==id)r->painted++;
    }
}
