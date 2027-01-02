#!/usr/bin/python3
"""Check field text at 240 x 160 and export a contact sheet using the actual native renderer."""
from pathlib import Path
import sys,tempfile,subprocess
from PIL import Image
root=Path(__file__).resolve().parents[2]
out=Path(sys.argv[1]).resolve()
out.mkdir(parents=True,exist_ok=False)
c=r"""
static void frame(const char *name,int i,int save) {
    page(name,i);
    redraw();
    if(!save)return;
    char path[80];
    snprintf(path,sizeof path,"%s-%02d.rgb",name,i);
    FILE *f=fopen(path,"wb");
    if(!f)exit(2);
    for(unsigned j=0;j<240*160;j++){
        unsigned v=preview_pixels[j];
        for(int k=0;k<15;k+=5)fputc(((v>>k)&31)*255/31,f);
    }
    fclose(f);
}
int main(void){
    volatile GameState *g=&game_state;
    rules_init(g);
    for(int i=0;i<4;i++){g->menu_row=i;g->idle_ticks=64*i;frame("title",i,1);}
    for(unsigned m=0;m<12;m++) {
        unsigned bit=1u<<m;
        rules_init(g);g->phase=OVERWORLD;g->map_book=g->region=m;
        g->map_x=world_spawn_x(m);g->map_y=world_spawn_y(m);
        frame("map",m,1);
        g->phase=NPC_DIALOG;
        for(unsigned f=0;f<8;f++){
            g->friends[m]=f;
            g->phase=NPC_DIALOG;
            g->guide_step=0;frame("guide",m,f==0);
            g->phase=BOND;
            for(unsigned choice=0;choice<2;choice++)for(unsigned n=0;n<5;n++){
                g->bond_page=n;g->bond_choice=choice;
                g->request_on=n==2||n==3?bit:0;
                g->request_done=n==4?bit:0;g->request_ready=n==3?bit:0;
                const char *name=n==0?(f?"story":"locked"):n==1?"choice":n==2?"task":n==3?"reply":"letter";
                frame(name,m,!choice && (f==7 || (!f && !n)));
            }
        }
        g->phase=OVERWORLD;g->request_done=0;g->request_ready=bit;
        frame("turnin",m,1);g->request_ready=0;
        for(unsigned y=1;y<=5;y++)for(unsigned x=1;x<=13;x++){
            if(!world_walkable(m,x,y))continue;
            g->map_x=x;g->map_y=y;
            int near=hide_near(m,x,y),spot=hide_here(m,x,y);
            frame(near?"clue":spot?"point":"trail",m,near||spot);
        }
        g->phase=HIDE;g->hide_found=bit;g->hide_new=1;frame("stamp",m,1);
        g->hide_found=LAND_MASK;g->hide_new=0;frame("notes",m,1);
        g->book_region=m;g->book_page=2;g->request_done=LAND_MASK;
        g->phase=FIELD_BOOK;frame("collection",m,1);
        g->phase=BOND_FILE;frame("mail",m,1);
        g->phase=HIDE_FILE;frame("stored",m,1);
        g->phase=FIELD_BOOK;g->request_done=0;g->request_on=bit;
        for(unsigned n=0;n<9;n++){
            g->reminder_map=m;g->reminder=n+1;g->request_ready=n%2?bit:0;
            frame("booking",m,n==1);
        }
        g->reminder=g->request_ready=0;
        g->phase=PLAY;g->trip_region=m;g->hide_pass=1;
        for(unsigned i=0;i<9;i++){
            g->habitat=i/3;g->selection=i%3;
            g->request_on=bit;frame("field",m,i==bond_target(m,0));
            g->request_ready=bit;frame("sent",m,i==bond_target(m,0));
            g->request_ready=0;
        }
    }
    printf("pages=%d text_issues=%d\n",pages,bad);
    return bad!=0;
}"""
with tempfile.TemporaryDirectory() as td:
    t=Path(td);src=t/'field.c'
    game=(root/'src/game/game.c').read_text()
    hook='static void text(int x,int y,const char *s,Color c,int scale) {'
    assert game.count(hook)==1
    game=game.replace(hook,hook+'probe(x,y,s,scale);').replace('int w,int h,Color c) {','int w,int h,Color c) { if(w>=5 && h>=7) for(int j=y;j<y+h;j++)for(int i=x;i<x+w;i++)if((unsigned)i<240 && (unsigned)j<160)occupied[j*240+i]=0;')
    src.write_text('#define GAME_PREVIEW\n#include <stdlib.h>\n'+(root/'scripts/qa/layout.c').read_text()+game+c)
    subprocess.run(['gcc','-O2','-std=c99','-Isrc/game','-Ibuild/game_assets',src,'src/game/rules.c','-o',t/'check'],cwd=root,check=True)
    ret=subprocess.run([t/'check'],cwd=t)
    for path in t.glob('*.rgb'):
        im=Image.frombytes('RGB',(240,160),path.read_bytes())
        im.resize((720,480),Image.Resampling.NEAREST).save(out/(path.stem+'.png'))
    sys.exit(ret.returncode)

