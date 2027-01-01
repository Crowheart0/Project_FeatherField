#include "platform.h"
#include "font.h"
#include "music_bank.h"
#define MMIO(a) (*(volatile uint32_t *)(a))
#define UART 0x101f1000u
#define KBD 0x10006000u
#define LCD 0x10120000u
#define TIMER 0x101e2000u
#define AUDIO 0x10004000u
static uint32_t framebuffer[640*480] __attribute__((aligned(4096)));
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
    MMIO(LCD+0x10)=(uint32_t)framebuffer;MMIO(LCD+0x18)=0x192b;
    MMIO(AUDIO+0x78)=0;MMIO(AUDIO+0x78)=0x19;
    codec(2,0);codec(0x18,0);codec(0x2a,1);codec(0x2c,22050);
    MMIO(AUDIO+4)=0x10019; /* 16-bit, noncompact FIFO, stereo slots 3/4 */
}
void keyboard_poll(EventQueue *q) {
    /* Leave excess bytes in PL050 instead of truncating E0/F0 key sequences. */
    for(unsigned i=0;i<32 && q->count<32 && (MMIO(KBD+4)&16);i++) queue_push(q,MMIO(KBD+8)&255);
}
int keyboard_decode(unsigned code,unsigned *mask) {
    static unsigned release,extended;
    if(code==0xf0){release=1;return 0;} if(code==0xe0){extended=1;return 0;}
    unsigned bit=0; int command=0;
    if(extended) {switch(code){case 0x74:bit=16;break;case 0x6b:bit=32;break;case 0x75:bit=64;break;case 0x72:bit=128;break;}}
    else switch(code) {
    case 0x1a:case 0x29:bit=1;break;case 0x22:bit=2;break;case 0x5a:bit=8;break;case 0x59:bit=4;break;
    case 0x4d:command='P';break;case 0x03:command='S';break;case 0x01:command='L';break;case 0x09:command='D';break;
    }
    if(bit) {if(release)*mask&=~bit;else *mask|=bit;}
    if(release) command=0;
    release=0;extended=0;return command;
}
void audio_toggle(void) {playing=!playing;}
int audio_playing(void) {return playing;}
unsigned audio_count(void) {return samples;}
unsigned audio_track(void) {return track_id;}
unsigned audio_track_position(void) {return position/2;}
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
    const unsigned char *p=_binary_build_music_pcm_start+offset;
    return (int16_t)(p[0]|((unsigned)p[1]<<8));
}
void audio_pump(void) {
    unsigned start=music_offsets[track_id],bytes=music_offsets[track_id+1]-start;
    /* Bounded work even with the unlimited 'none' backend. Always preserve stereo pairs. */
    for(unsigned i=0;i<512 && !(MMIO(AUDIO+8)&32);i++) {
        unsigned value=0;
        if(playing) {
            int sample=sample_at(start+position);
            if(blend_left) {
                int weight=(int)blend_left;
                sample=(sample_at(previous_position)*weight+sample*(BLEND_FRAMES-weight))/BLEND_FRAMES;
                previous_position+=2;
                if(previous_position==previous_end) previous_position=previous_start;
                blend_left--;
            }
            value=(uint16_t)sample;
            position+=2;
            if(position==bytes) position=0;
        }
        MMIO(AUDIO+0x90)=value;MMIO(AUDIO+0x90)=value;samples++;
    }
}
void screen_rect(int x,int y,int w,int h,unsigned c) {
    for(int j=y;j<y+h;j++)for(int i=x;i<x+w;i++)if(i>=0&&i<640&&j>=0&&j<480)framebuffer[j*640+i]=c;
}
void screen_text(int x,int y,const char *s,unsigned c,int scale) {
    while(*s) {unsigned ch=(unsigned char)*s++;if(ch<32||ch>126)ch=32;
        for(int row=0;row<7;row++)for(int col=0;col<5;col++)if(kernel_font[ch-32][row]&(1<<(4-col)))screen_rect(x+col*scale,y+row*scale,scale,scale,c);
        x+=6*scale;
    }
}
void screen_number(int x,int y,unsigned v,unsigned c) {char b[12],s[12];unsigned n=0;do{b[n++]=(char)('0'+v%10);v/=10;}while(v);for(unsigned i=0;i<n;i++)s[i]=b[n-i-1];s[n]=0;screen_text(x,y,s,c,1);}
void screen_game_rows(Gba *g,unsigned first,unsigned count) {
    for(unsigned y=first;y<first+count && y<160;y++) for(unsigned x=0;x<240;x++) {
        unsigned a=2*(y*240+x),p=g->vram[a]|((unsigned)g->vram[a+1]<<8);
        unsigned c=((p&31)<<19)|(((p>>5)&31)<<11)|(((p>>10)&31)<<3);
        unsigned o=(90+y*2)*640+80+x*2;
        framebuffer[o]=c;framebuffer[o+1]=c;framebuffer[o+640]=c;framebuffer[o+641]=c;
    }
}
