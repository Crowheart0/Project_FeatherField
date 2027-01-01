"""Exhaustive layout check using the production 240 x 160 renderer."""
import json,functools,subprocess,tempfile
from pathlib import Path
from run import ROOT
@functools.lru_cache()
def check():
    with tempfile.TemporaryDirectory() as temp:
        target=Path(temp)/'layout.c'
        hook='static void text(int x,int y,const char *s,Color c,int scale) {'
        game=(ROOT/'src/game/game.c').read_text()
        assert hook in game
        target.write_text('#define GAME_PREVIEW\n'+Path(__file__).with_suffix('.c').read_text()+
           game.replace(hook,hook+'probe(x,y,s,scale);').replace('int w,int h,Color c) {','int w,int h,Color c) { if(w>=5 && h>=7) for(int j=y;j<y+h;j++)for(int i=x;i<x+w;i++)if((unsigned)i<240 && (unsigned)j<160)occupied[j*240+i]=0;')+r"""
int main(void){
    rules_init(&game_state);game_state.phase=FIELD_BOOK;
    page("blank",0);book_screen();
    for(unsigned i=0;i<39;i++){
        unsigned mask=behavior_possible(i);
        game_state.album_cursor=i;
        game_state.photo[i]=0;game_state.behavior[i]=0;
        page("empty",i);book_screen();
        if(numerator || denominator!=(int)rules_count(mask))bad++;
        for(unsigned pose=0;pose<4;pose++)if(mask&(1u<<pose)){
            game_state.photo_detail=1;game_state.photo_mode=pose+1;
            page("missing",i*4+pose);book_screen();
            unsigned meta=3u|(pose<<2)|((i>=30?12:0)<<6);
            game_state.photo[i]=meta;game_state.origin[i]=1;
            game_state.first_context[i]=meta;game_state.behavior[i]|=1u<<pose;
            game_state.prints[i][pose]=(PhotoPrint){meta,0x14a5294,120+56*256};
            page("detail",i*4+pose);book_screen();
            game_state.photo_detail=0;game_state.photo_mode=0;
            page("album",i*4+pose);book_screen();
            if(numerator==(int)rules_count(game_state.behavior[i]) && denominator==(int)rules_count(mask))denoms++;
            else bad++;
        }
    }
    game_state.book_page=4;game_state.trail_marks=LAND_MASK;
    page("stamps",0);book_screen();int partial=completion;
    for(int i=0;i<4;i++)game_state.seasonal[i]=1;
    page("both",0);book_screen();
    rules_init(&game_state);game_state.cleared_mask=1u<<11;
    page("liaoning",0);finale_screen();int one=trips;
    game_state.cleared_mask=LAND_MASK;page("all",0);finale_screen();
    for(int i=0;i<12;i++)for(int mode=0;mode<3;mode++)for(int b=0;b<2;b++){
        rules_init(&game_state);game_state.phase=NPC_DIALOG;game_state.map_book=game_state.region=i;
        if(mode)game_state.cleared_mask=1u<<i;
        if(mode==1)game_state.reward_flags=1u<<i;
        game_state.branch=game_state.reply=b;
        for(int k=0;k<6+mode;k++){
            game_state.guide_step=k;page("npc",i*100+10*mode+k);guide_screen();
        }
    }
    rules_init(&game_state);game_state.reward_flags=4095;game_state.about_gift=game_state.sea_gift=1;
    for(int i=0;i<14;i++){game_state.menu_row=i;page("gift",i);gifts_screen();}
    rules_init(&game_state);game_state.phase=PLAY;game_state.audio_off=3;
    for(int i=0;i<18;i++){
        game_state.badge_banner_ticks=1;game_state.badge_banner_id=i;
        page("alert",i);field_caption();badge_banner();
        int visible=0;
        for(int pixel=240*100;pixel<240*107;pixel++)visible+=gray(preview_pixels[pixel])+6<gray(GOLD);
        if(visible<50)bad++;
        game_state.badge_banner_ticks=0;
        page("clear",i);badge_banner_step();
    }
    for(int i=0;i<13;i++){game_state.region=i;game_state.score=2047;page("max",i);results();}
    printf("%d %d %d %d %d %d %d %d %d\n",pages,bad,score_ok,seen_possible>=39 && denoms==74,!partial&&completion==1,!one&&trips==1,guide_keys,short_tip,alert_keys);
}
""")
        exe=str(target.with_suffix(''))
        subprocess.run(['gcc','-std=c99','-O2','-Isrc/game','-Ibuild/game_assets',str(target),'src/game/rules.c','-o',exe],cwd=ROOT,check=True)
        r=subprocess.run([exe],capture_output=True,text=True,check=True)
        return list(map(int,r.stdout.split())),r.stderr.splitlines()
def visual(n):
    values,errors=check()
    return bool(values[{13:3,19:4,27:5}[n]])
def q38(out):
    (pages,bad,nums,*rest),errors=check()
    keys,tips,alerts=rest[3:]
    ok=not bad and nums==13 and keys==114 and tips==148 and alerts>=18 and all(rest[:3])
    return dict(_status='PASS' if ok else 'FAIL',
       summary=f'扫描 {pages} 页，布局与灰度检查异常 {bad} 处，2047 大字正确显示 {nums}/13，图册与返回提示 {keys}/{tips}，静音徽章提示 {alerts} 次',errors=errors,checks=rest)
