#ifndef FEATHER_PLATFORM_H
#define FEATHER_PLATFORM_H
#include <stdint.h>
#include "services.h"
void uart_puts(const char *s);
void uart_num(unsigned v);
void uart_hex(unsigned v);
void platform_init(void);
unsigned clock_us(void);
void keyboard_poll(EventQueue *q);
int keyboard_decode(unsigned code,unsigned *mask);
void audio_fx(unsigned event);
void audio_fx_toggle(void);
void audio_fx_reset(unsigned event);
unsigned audio_fx_count(void);
unsigned audio_fx_dropped(void);
unsigned audio_fx_started(void);
unsigned audio_fx_finished(void);
int audio_boot_checks(void (*emit)(const char*,int));
void audio_pump(void);
void audio_toggle(void);
void audio_select(unsigned track);
unsigned audio_track(void);
unsigned audio_track_position(void);
unsigned audio_switch_count(void);
unsigned audio_count(void);
int audio_playing(void);
void screen_rect(int x,int y,int w,int h,unsigned color);
void screen_text(int x,int y,const char *text,unsigned color,int scale);
void screen_number(int x,int y,unsigned value,unsigned color);
void screen_game_reset(void);
int screen_game_present(Gba *g);
#endif
