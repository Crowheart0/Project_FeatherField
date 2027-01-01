#ifndef FEATHER_SERVICES_H
#define FEATHER_SERVICES_H
#include "gba.h"
typedef struct { unsigned data[32],head,tail,count,dropped; } EventQueue;
int queue_push(EventQueue *q,unsigned value);
int queue_pop(EventQueue *q,unsigned *value);
void snapshot_clear(void);
void snapshot_save(const Gba *g);
int snapshot_load(Gba *g);
int snapshot_valid(void);
#endif
