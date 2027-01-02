#include "platform.h"
#include "font.h"
#include "music_bank.h"
#include "effects_bank.h"
#include "../game/field_sound.h"
#include "../game/rules.h"
#include <stddef.h>
#define MMIO(a) (*(volatile uint32_t *)(a))
#define UART 0x101f1000u
#define KBD 0x10006000u
#define LCD 0x10120000u
#define TIMER 0x101e2000u
#define AUDIO 0x10004000u
static uint32_t framebuffer[2][640*480] __attribute__((aligned(4096)));
static unsigned front_buffer,present_row,present_seq,present_valid;
static uint8_t present_pixels[240*160*2];
extern const unsigned char _binary_build_music_pcm_start[];
static unsigned samples,track_id,position,switches;
static unsigned previous_start,previous_position,previous_end,blend_left;
enum { BLEND_FRAMES=256 };
static int playing=1;
void uart_puts(const char *s) {while(*s) {while(MMIO(UART+0x18)&32){} MMIO(UART)=(unsigned char)*s++;}}
void uart_num(unsigned v) {char b[11]; unsigned n=0; do {b[n++]=(char)('0'+v%10);v/=10;}while(v);while(n){char s[2]={b[--n],0};uart_puts(s);}}
void uart_hex(unsigned v) {char b[9]; for(unsigned i=0;i<8;i++)b[i]="0123456789abcdef"[(v>>(28-4*i))&15];b[8]=0;uart_puts(b);}
unsigned clock_us(void) {return ~MMIO(TIMER+4);}
static void codec(unsigned reg,unsigned value) {MMIO(AUDIO+0x5c)=value<<4; MMIO(AUDIO+0x54)=reg<<12;}
void platform_init(void) {
    MMIO(TIMER+8)=0;MMIO(TIMER)=0xffffffff;MMIO(TIMER+8)=0x82;
    MMIO(KBD)=4;MMIO(KBD+12)=8;MMIO(KBD+8)=0xf4;
    /* 640x480 TFT, 32-bit words; Versatile's PL110 uses the PL111 control order. */
    MMIO(LCD+0)=0x3f1f3f9c;MMIO(LCD+4)=0x090b61df;MMIO(LCD+8)=0x067f1800;
    MMIO(LCD+0x10)=(uint32_t)framebuffer[front_buffer];MMIO(LCD+0x18)=0x192b;
    MMIO(AUDIO+0x78)=0;MMIO(AUDIO+0x78)=0x19;
    codec(2,0);codec(0x18,0);codec(0x2a,1);codec(0x2c,22050);
    MMIO(AUDIO+4)=0x10019; /* 16-bit, noncompact FIFO, stereo slots 3/4 */
}
void keyboard_poll(EventQueue *q) {
    /* Leave excess bytes in PL050 instead of truncating E0/F0 key sequences. */
    for(unsigned i=0;i<32 && q->count<32 && (MMIO(KBD+4)&16);i++) queue_push(q,MMIO(KBD+8)&255);
}
int keyboard_decode(unsigned code,unsigned *mask) {
    static unsigned release,extended,aliases,commands;
    if(code==0xf0){release=1;return 0;} if(code==0xe0){extended=1;return 0;}
    unsigned bit=0; int command=0;
    if(extended) {switch(code){case 0x74:bit=16;break;case 0x6b:bit=32;break;case 0x75:bit=64;break;case 0x72:bit=128;break;case 0x5a:bit=8;break;}}
    else switch(code) {
    case 0x1c:case 0x1a:case 0x29:bit=1;break; /* A, Z, Space */
    case 0x32:case 0x22:bit=2;break;           /* B, X */
    case 0x0d:case 0x59:bit=4;break;           /* Tab, Right Shift */
    case 0x5a:bit=8;break;
    case 0x76:bit=256;break;                   /* Esc: GBA R, pause menu */
    case 0x0a:command='R';break;              /* F8: selected interrupted slot */
    case 0x3a:command='M';break;case 0x4d:command='P';break;case 0x03:command='S';break;case 0x01:command='L';break;case 0x09:command='D';break;
    }
    if(bit && bit<=8) {
        unsigned physical = code==0x1c?1:code==0x1a?2:code==0x29?4:
                            code==0x32?8:code==0x22?16:code==0x0d?32:code==0x59?64:extended?256:128;
        if(release) aliases &= ~physical; else aliases |= physical;
        *mask=(*mask & ~15u) | !!(aliases & 7) | (!!(aliases & 24)<<1) | (!!(aliases & 96)<<2) | (!!(aliases & 384)<<3);
    } else if(bit) {if(release)*mask&=~bit;else *mask|=bit;}
    if(command) {
        unsigned key=1u<<((unsigned)command-'A');
        if(release)commands&=~key;
        else if(commands&key)command=0;
        else commands|=key;
    }
    if(release) command=0;
    release=0;extended=0;return command;
}
void audio_toggle(void) {playing=!playing;}
int audio_playing(void) {return playing;}
unsigned audio_count(void) {return samples;}
unsigned audio_track(void) {return track_id;}
unsigned audio_track_position(void) {return position;}
unsigned audio_switch_count(void) {return switches;}
void audio_select(unsigned next) {
    if(next>=sizeof music_offsets/sizeof music_offsets[0]-1 || next==track_id) return;
    previous_start=music_offsets[track_id];
    previous_position=previous_start+position;
    previous_end=music_offsets[track_id+1];
    /* At most 11.6 ms of the outgoing track smooths a live map transition. */
    blend_left=playing?BLEND_FRAMES:0;
    track_id=next;
    position=0;
    switches++;
}
static int sample_at(unsigned offset) {
    /* Music PCM is signed 8-bit mono; one byte per 22050 Hz frame. */
    const signed char *p=(const signed char *)_binary_build_music_pcm_start+offset;
    return (int)p[0]*256;
}
extern const unsigned char _binary_build_effects_pcm_start[];
static int fx_sample(unsigned pos) {
    const unsigned char *p=_binary_build_effects_pcm_start+pos*2;
    return (int16_t)(p[0]|((unsigned)p[1]<<8));
}
static unsigned fx_seen,fx_count,fx_pos[2],fx_end[2];
static unsigned fx_drops,fx_starts,fx_finishes,fx_pending[2];
static unsigned fx_queue[8],fx_queue_len;
static int effects_enabled=1;
unsigned audio_fx_count(void) { return fx_count; }
unsigned audio_fx_dropped(void) { return fx_drops; }
unsigned audio_fx_started(void) { return fx_starts; }
unsigned audio_fx_finished(void) { return fx_finishes; }
void audio_fx_reset(unsigned event) {
    fx_seen=event; fx_end[0]=fx_end[1]=0; fx_queue_len=0;
}
void audio_fx_toggle(void) {
    effects_enabled=!effects_enabled; fx_end[0]=fx_end[1]=0;
    if(!effects_enabled) fx_queue_len=0;
}
static unsigned fx_priority(unsigned id) {
    /* Gift and badge cues outrank incidental clicks when the queue is full;
       ties keep queue order. */
    return (id==FX_GIFT || id==FX_BADGE) ? 2u : 1u;
}
void audio_fx(unsigned event) {
    if(event==fx_seen) return;
    fx_seen=event;
    unsigned id=event&255;
    if(!id || id>=FX_COUNT || !effects_enabled) return;
    fx_count++;
    if(fx_queue_len<8) { fx_queue[fx_queue_len++]=id; return; }
    /* A full queue either refuses this cue or evicts exactly one older cue.
       Deliberate mute/reset cancellation is not an overflow. */
    fx_drops++;
    unsigned worst=0,worst_score=fx_priority(fx_queue[0]);
    for(unsigned i=1;i<fx_queue_len;i++) {
        unsigned score=fx_priority(fx_queue[i]);
        if(score<worst_score) { worst=i; worst_score=score; }
    }
    if(fx_priority(id)>worst_score) {
        /* Append the newcomer after all surviving cues of the same priority. */
        for(unsigned i=worst+1;i<fx_queue_len;i++) fx_queue[i-1]=fx_queue[i];
        fx_queue[fx_queue_len-1]=id;
    }
}
static void fx_fill_voices(void) {
    for(unsigned v=0;v<2 && fx_queue_len;v++) {
        if(fx_pos[v]<fx_end[v]) continue;
        unsigned pick=0,best=fx_priority(fx_queue[0]);
        for(unsigned i=1;i<fx_queue_len;i++) {
            unsigned score=fx_priority(fx_queue[i]);
            if(score>best) { best=score; pick=i; }
        }
        unsigned id=fx_queue[pick];
        for(unsigned i=pick+1;i<fx_queue_len;i++) fx_queue[i-1]=fx_queue[i];
        fx_queue_len--;
        fx_pos[v]=fx_offsets[id];
        fx_end[v]=fx_offsets[id+1];
        fx_pending[v]=1;
    }
}
/* Called only at boot before any real event or decoded frame. Exercise
   the same bounded queues used by audio_pump, then restore the idle state. */
int audio_boot_checks(void (*emit)(const char*,int)) {
    unsigned track=track_id, pos=position, changes=switches;
    audio_select(track);
    audio_select(sizeof music_offsets/sizeof music_offsets[0]-1);
    audio_select(0xffffffffu);
    audio_fx(0);audio_fx(FX_COUNT);audio_fx(255);
    int valid=track_id==track && position==pos && changes==switches && !fx_count && !fx_queue_len;
    emit("AUDIO-06",valid);
    for(unsigned i=1;i<=8;i++) {
        unsigned event=(i<<8)|FX_PAGE;
        audio_fx(event);audio_fx(event);
    }
    int priority=fx_queue_len==8 && fx_count==8;
    audio_fx(0x900|FX_GIFT);audio_fx(0xa00|FX_BADGE);audio_fx(0xb00|FX_TALK);
    priority &= fx_queue_len==8 && fx_drops==3;
    fx_fill_voices();
    priority &= fx_queue_len==6 && fx_pos[0]==fx_offsets[FX_GIFT] && fx_pos[1]==fx_offsets[FX_BADGE]
             && !fx_starts && !fx_finishes;
    for(unsigned i=0;i<6;i++) priority &= fx_queue[i]==FX_PAGE;
    audio_fx_toggle();audio_fx(0xc00|FX_GIFT);
    priority &= !fx_queue_len && !fx_end[0] && !fx_end[1];
    audio_fx_toggle();audio_fx(0xd00|FX_STEP);
    priority &= fx_queue_len==1 && fx_queue[0]==FX_STEP;
    audio_fx_reset(0);fx_pos[0]=fx_pos[1]=fx_count=0;
    fx_pending[0]=fx_pending[1]=fx_drops=0;
    emit("AUDIO-07",priority);
    return !valid+!priority;
}
void audio_pump(void) {
    unsigned start=music_offsets[track_id],bytes=music_offsets[track_id+1]-start;
    /* Bounded work even with the unlimited 'none' backend. Always preserve stereo pairs. */
    fx_fill_voices();
    for(unsigned i=0;i<512 && !(MMIO(AUDIO+8)&32);i++) {
        int sample=0;
        if(playing) {
            sample=sample_at(start+position);
            if(blend_left) {
                int weight=(int)blend_left;
                sample=(sample_at(previous_position)*weight+sample*(BLEND_FRAMES-weight))/BLEND_FRAMES;
                previous_position+=1;
                if(previous_position>=previous_end) previous_position=previous_start;
                blend_left--;
            }
            position+=1;
            if(position>=bytes) position=0;
        }
        /* Muting music never suspends or queues up voices for a later replay. */
        for(unsigned v=0;v<2;v++) {
            if(fx_pos[v]>=fx_end[v])continue;
            if(fx_pending[v]) {fx_pending[v]=0;fx_starts++;}
            sample+=fx_sample(fx_pos[v]++);
            if(fx_pos[v]==fx_end[v])fx_finishes++;
        }
        if((i&63)==0) fx_fill_voices();
        if(sample>32767) sample=32767;
        if(sample< -32768) sample= -32768;
        unsigned value=(uint16_t)sample;
        MMIO(AUDIO+0x90)=value;MMIO(AUDIO+0x90)=value;samples++;
    }
}
void screen_rect(int x,int y,int w,int h,unsigned c) {
    /* The OS border/HUD lives outside the game viewport. Keep it in both
       buffers so publishing a completed game frame preserves diagnostics. */
    for(int j=y;j<y+h;j++)for(int i=x;i<x+w;i++)if(i>=0&&i<640&&j>=0&&j<480)
        framebuffer[0][j*640+i]=framebuffer[1][j*640+i]=c;
}
void screen_text(int x,int y,const char *s,unsigned c,int scale) {
    while(*s) {unsigned ch=(unsigned char)*s++;if(ch<32||ch>126)ch=32;
        for(int row=0;row<7;row++)for(int col=0;col<5;col++)if(kernel_font[ch-32][row]&(1<<(4-col)))screen_rect(x+col*scale,y+row*scale,scale,scale,c);
        x+=6*scale;
    }
}
void screen_number(int x,int y,unsigned v,unsigned c) {char b[12],s[12];unsigned n=0;do{b[n++]=(char)('0'+v%10);v/=10;}while(v);for(unsigned i=0;i<n;i++)s[i]=b[n-i-1];s[n]=0;screen_text(x,y,s,c,1);}
static void screen_game_rows(const uint8_t *pixels,unsigned first,unsigned count) {
    for(unsigned y=first;y<first+count && y<160;y++) {
        unsigned top=36+y*5/2;
        uint32_t *row=framebuffer[front_buffer^1]+top*640+20;
        for(unsigned x=0;x<240;x++) {
            unsigned a=2*(y*240+x),p=pixels[a]|((unsigned)pixels[a+1]<<8);
            unsigned c=((p&31)<<19)|(((p>>5)&31)<<11)|((p>>10&31)<<3);
            *row++=c; *row++=c;
            if(x&1) *row++=c;
        }
        row=framebuffer[front_buffer^1]+top*640+20;
        for(unsigned i=0;i<600;i++) row[i+640]=row[i];
        if(y&1) for(unsigned i=0;i<600;i++) row[i+1280]=row[i];
    }
}
void screen_game_reset(void) {
    /* A restored snapshot can reuse a sequence number. Discard only unfinished
       staging; keep the last complete visible frame until the guest is ready. */
    present_row=present_valid=0;
}
int screen_game_present(Gba *g) {
    const unsigned state=0x02000000u;
    if(!present_row) {
        unsigned seq=gba_read(g,state+offsetof(GameState,render_seq),4);
        if(!seq || (present_valid && seq==present_seq) ||
           gba_read(g,state,4)!=0x46454154u ||
           gba_read(g,state+offsetof(GameState,render_busy),4) ||
           g->dma_remaining || (gba_read(g,0x04000000,2)&0x87u)!=3u) return 0;
        /* The guest is stopped while this snapshot is copied. No row can come
           from a later clear, even if the following guest slice starts one. */
        for(unsigned i=0;i<sizeof present_pixels;i++) present_pixels[i]=g->vram[i];
        present_seq=seq;present_valid=1;
    }
    screen_game_rows(present_pixels,present_row,8);
    present_row+=8;
    if(present_row<160) return 0;
    present_row=0;
    front_buffer^=1;
    /* PL110 starts scanning the fully composed buffer at the next refresh. */
    MMIO(LCD+0x10)=(uint32_t)framebuffer[front_buffer];
    return 1;
}
