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
/* v2 at 0x00e00000 had overlapping, unchecked records. Never overwrite it
   or try to restore an embedded address from it. v3 starts above the 16 MiB
   kernel reservation in link.ld. The boot tests use a separate bank. */
enum { SAVE_BASE=0x01000000u, SAVE_STRIDE=0x80000u, SAVE_ROLLBACK=0x01200000u,
       SAVE_SCRATCH=0x02000000u };
typedef struct {
    uint32_t magic,version,bytes,rom_hash,checksum;
    Gba image;
} SaveRecord;
typedef union {
    SaveRecord record;
    uint8_t storage[SAVE_STRIDE];
} SaveSlot;
void save_bank_write(SaveSlot *bank,unsigned slot,const Gba *g);
int save_bank_read(const SaveSlot *bank,unsigned slot,Gba *g);
uint32_t save_bank_summary(const SaveSlot *bank,unsigned slot,const Gba *g);
int save_slot_valid(unsigned slot);
int save_import_journal(unsigned slot,Gba *vm);
int save_slot_write(unsigned slot,const Gba *g);
unsigned save_pending_rollbacks(void);
int save_slot_rollback(unsigned slot);
int save_slot_read(unsigned slot,Gba *g);
uint32_t save_slot_summary(unsigned slot);
uint32_t save_slot_tag(unsigned slot,unsigned summary);
#endif
