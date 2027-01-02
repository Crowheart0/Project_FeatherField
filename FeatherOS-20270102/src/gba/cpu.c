#include "gba.h"
#define N 0x80000000u
#define Z 0x40000000u
#define C 0x20000000u
#define V 0x10000000u
static uint32_t reg(Gba *g,unsigned r) { return g->r[r]+(r==15?8:0); }
static uint32_t ror(uint32_t a,unsigned n) { n&=31; return n?(a>>n)|(a<<(32-n)):a; }
static int condition(uint32_t f,unsigned c) {
    int n=!!(f&N),z=!!(f&Z),cy=!!(f&C),v=!!(f&V);
    switch(c) {
    case 0:return z; case 1:return !z; case 2:return cy; case 3:return !cy;
    case 4:return n; case 5:return !n; case 6:return v; case 7:return !v;
    case 8:return cy&&!z; case 9:return !cy||z; case 10:return n==v;
    case 11:return n!=v; case 12:return !z&&n==v; case 13:return z||n!=v;
    case 14:return 1; default:return 0;
    }
}
static uint32_t shift(uint32_t v,unsigned type,unsigned n,int byreg,unsigned *carry) {
    if(!n) {
        if(byreg || type==0) return v;
        if(type==3) {unsigned c=*carry; *carry=v&1; return (v>>1)|(c<<31);}
        n=32;
    }
    switch(type) {
    case 0:*carry=n>32?0:(v>>(32-n))&1; return n>=32?0:v<<n;
    case 1:*carry=n>32?0:(v>>(n-1))&1; return n>=32?0:v>>n;
    case 2:if(n>=32) {*carry=v>>31; return (uint32_t)((int32_t)v>>31);}
           *carry=(v>>(n-1))&1; return (uint32_t)((int32_t)v>>n);
    default:n&=31; v=ror(v,n); *carry=v>>31; return v;
    }
}
static uint32_t operand(Gba *g,uint32_t op,unsigned *carry) {
    if(op&(1<<25)) {unsigned s=((op>>8)&15)*2; uint32_t v=ror(op&255,s); if(s)*carry=v>>31; return v;}
    int byreg=!!(op&16); unsigned s=byreg?(reg(g,(op>>8)&15)&255):((op>>7)&31);
    uint32_t value=reg(g,op&15);
    if(byreg && (op&15)==15)value+=4; /* ARM7 extra register-shift pipeline cycle. */
    return shift(value,(op>>5)&3,s,byreg,carry);
}
static void nz(Gba *g,uint32_t r) {g->cpsr=(g->cpsr&~(N|Z))|(r&N)|(r?0:Z);}
static uint32_t add(Gba *g,uint32_t a,uint32_t b,unsigned carry,int flags) {
    uint64_t sum=(uint64_t)a+b+carry; uint32_t r=(uint32_t)sum;
    if(flags) {nz(g,r); g->cpsr=(g->cpsr&~(C|V))|((sum>>32)?C:0)|((~(a^b)&(a^r)&N)?V:0);}
    return r;
}
static uint32_t observed_word(const uint8_t *p) {
    return p[0]|((uint32_t)p[1]<<8)|((uint32_t)p[2]<<16)|((uint32_t)p[3]<<24);
}
static void run(Gba *g,unsigned budget,const uint8_t *watch,uint32_t initial) {
    while(budget && !g->fault) {
        if(watch && observed_word(watch)!=initial) break;
        if(g->dma_remaining) {
            unsigned n=budget<256?budget:256;
            if(n>g->dma_remaining)n=g->dma_remaining;
            gba_dma_step(g,n);budget-=n;continue;
        }
        budget--;
        uint32_t pc=g->r[15],op=gba_read(g,pc,4),next=pc+4;
        if(++g->instructions==0)g->io[6]=(uint8_t)((g->io[6]+64u)%228u);
        g->fault_pc=pc; g->fault_op=op;
        if(g->fault) break;
        if(!condition(g->cpsr,op>>28)) {g->r[15]=next; continue;}
        unsigned rd=(op>>12)&15,rn=(op>>16)&15;
        if((op&0x0ffffff0)==0x012fff10) {
            next=reg(g,op&15); if(next&1) g->fault=2; next&=~3u;
        } else if((op&0x0e000000)==0x0a000000) {
            if(op&(1<<24)) g->r[14]=pc+4;
            next=pc+8+((int32_t)(op<<8)>>6);
        } else if((op&0x0f8000f0)==0x00800090) {
            uint64_t product;
            uint32_t a=reg(g,op&15),b=reg(g,(op>>8)&15);
            if(op&(1<<22)) product=(uint64_t)((int64_t)(int32_t)a*(int32_t)b);
            else product=(uint64_t)a*b;
            if(op&(1<<21)) product+=((uint64_t)g->r[rn]<<32)|g->r[rd];
            g->r[rd]=(uint32_t)product; g->r[rn]=(uint32_t)(product>>32);
            if(op&(1<<20)) g->cpsr=(g->cpsr&~(N|Z))|(g->r[rn]&N)|(product?0:Z);
        } else if((op&0x0fc000f0)==0x00000090) {
            uint32_t result=reg(g,op&15)*reg(g,(op>>8)&15);
            if(op&(1<<21)) result+=reg(g,rd);
            g->r[rn]=result; if(op&(1<<20))nz(g,result);
        } else if((op&0x0e000090)==0x00000090) {
            unsigned kind=(op>>5)&3,load=!!(op&(1<<20));
            uint32_t base=reg(g,rn),off=(op&(1<<22))?((op&15)|((op>>4)&240)):reg(g,op&15);
            uint32_t updated=(op&(1<<23))?base+off:base-off;
            uint32_t addr=(op&(1<<24))?updated:base;
            if(kind==0 || (!load && kind!=1)) {g->fault=2;break;}
            if(load) {
                uint32_t val=gba_read(g,addr,kind==2?1:2);
                if(g->fault) break;
                if(kind==2)val=(uint32_t)(int32_t)(int8_t)val;
                if(kind==3)val=(uint32_t)(int32_t)(int16_t)val;
                g->r[rd]=val; if(rd==15)next=val&~3u;
            } else gba_write(g,addr,reg(g,rd),2);
            if(g->fault) break;
            if((op&(1<<21)) || !(op&(1<<24)))g->r[rn]=updated;
        } else if((op&0x0c000000)==0x04000000) {
            if((op&(1<<25)) && (op&16)) {g->fault=2;break;}
            unsigned carry=!!(g->cpsr&C); uint32_t off=op&4095;
            if(op&(1<<25)) off=shift(reg(g,op&15),(op>>5)&3,(op>>7)&31,0,&carry);
            uint32_t base=reg(g,rn),updated=(op&(1<<23))?base+off:base-off;
            uint32_t addr=(op&(1<<24))?updated:base; unsigned width=(op&(1<<22))?1:4;
            if(op&(1<<20)) {
                uint32_t val=gba_read(g,width==4?addr&~3u:addr,width);
                if(g->fault) break;
                if(width==4) val=ror(val,(addr&3)*8);
                g->r[rd]=val; if(rd==15)next=val&~3u;
            } else gba_write(g,width==4?addr&~3u:addr,reg(g,rd)+(rd==15?4:0),width);
            if(g->fault) break;
            if((op&(1<<21)) || !(op&(1<<24)))g->r[rn]=updated;
        } else if((op&0x0e000000)==0x08000000) {
            unsigned count=0; for(unsigned i=0;i<16;i++)if(op&(1u<<i))count++;
            if(!count || (op&(1<<22))) {g->fault=2;break;}
            uint32_t base=reg(g,rn),addr;
            if(op&(1<<23)) addr=base+((op&(1<<24))?4:0);
            else addr=base-4*count+((op&(1<<24))?0:4);
            for(unsigned i=0;i<16;i++) if(op&(1u<<i)) {
                if(op&(1<<20)) {
                    uint32_t val=gba_read(g,addr,4);
                    if(g->fault) break;
                    g->r[i]=val; if(i==15)next=val&~3u;
                } else {
                    gba_write(g,addr,reg(g,i)+(i==15?4:0),4);
                    if(g->fault) break;
                }
                addr+=4;
            }
            /* Keep earlier successful beats, stop at the fault, no base writeback. */
            if(g->fault) break;
            if(op&(1<<21))g->r[rn]=(op&(1<<23))?base+4*count:base-4*count;
        } else if((op&0x0c000000)==0) {
            unsigned opcode=(op>>21)&15,set=!!(op&(1<<20)),carry=!!(g->cpsr&C);
            /* TST/TEQ/CMP/CMN with S=0 are PSR/misc encodings, not ALU ops. */
            if(opcode>=8 && opcode<=11 && !set) {g->fault=2;break;}
            uint32_t a=reg(g,rn),b=operand(g,op,&carry),r=0; int logic=0,store=1;
            switch(opcode) {
            case 0:r=a&b;logic=1;break; case 1:r=a^b;logic=1;break;
            case 2:r=add(g,a,~b,1,set);break; case 3:r=add(g,b,~a,1,set);break;
            case 4:r=add(g,a,b,0,set);break; case 5:r=add(g,a,b,!!(g->cpsr&C),set);break;
            case 6:r=add(g,a,~b,!!(g->cpsr&C),set);break; case 7:r=add(g,b,~a,!!(g->cpsr&C),set);break;
            case 8:r=a&b;logic=1;store=0;set=1;break;case 9:r=a^b;logic=1;store=0;set=1;break;
            case 10:r=add(g,a,~b,1,1);store=0;break;case 11:r=add(g,a,b,0,1);store=0;break;
            case 12:r=a|b;logic=1;break;case 13:r=b;logic=1;break;
            case 14:r=a&~b;logic=1;break;case 15:r=~b;logic=1;break;
            }
            if(logic&&set) {nz(g,r); g->cpsr=(g->cpsr&~C)|(carry?C:0);}
            if(store) {g->r[rd]=r;if(rd==15)next=r&~3u;}
        } else {g->fault=2;}
        g->r[15]=next;
    }
}
void gba_run(Gba *g,unsigned budget) { run(g,budget,0,0); }
void gba_run_until_ewram_change(Gba *g,unsigned budget,unsigned offset) {
    /* The extra snapshot padding after physical EWRAM is not observable. */
    if(offset>0x40000u-4) {g->fault=1;return;}
    const uint8_t *watch=g->ewram+offset;
    run(g,budget,watch,observed_word(watch));
}
