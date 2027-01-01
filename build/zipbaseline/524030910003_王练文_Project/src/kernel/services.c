#include "services.h"
static Gba saved;
static int valid;
int queue_push(EventQueue *q,unsigned v) {
    if(q->count==32) { q->dropped++; return 0; }
    q->data[q->head]=v; q->head=(q->head+1)&31; q->count++; return 1;
}
int queue_pop(EventQueue *q,unsigned *v) {
    if(!q->count) return 0;
    *v=q->data[q->tail]; q->tail=(q->tail+1)&31; q->count--; return 1;
}
void snapshot_clear(void) { valid=0; }
void snapshot_save(const Gba *g) { saved=*g; valid=1; }
int snapshot_load(Gba *g) { if(!valid) return 0; *g=saved; return 1; }
int snapshot_valid(void) { return valid; }
