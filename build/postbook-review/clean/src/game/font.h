#ifndef FEATHER_FONT_H
#define FEATHER_FONT_H
/* Original compact 5x7 bitmap alphabet. Bit 4 is the leftmost pixel. */
static const unsigned char font_letters[26][7] = {
 {14,17,17,31,17,17,17}, {30,17,17,30,17,17,30},
 {14,17,16,16,16,17,14}, {30,17,17,17,17,17,30},
 {31,16,16,30,16,16,31}, {31,16,16,30,16,16,16},
 {14,17,16,23,17,17,15}, {17,17,17,31,17,17,17},
 {14,4,4,4,4,4,14}, {7,2,2,2,18,18,12},
 {17,18,20,24,20,18,17}, {16,16,16,16,16,16,31},
 {17,27,21,21,17,17,17}, {17,25,21,19,17,17,17},
 {14,17,17,17,17,17,14}, {30,17,17,30,16,16,16},
 {14,17,17,17,21,18,13}, {30,17,17,30,20,18,17},
 {15,16,16,14,1,1,30}, {31,4,4,4,4,4,4},
 {17,17,17,17,17,17,14}, {17,17,17,17,17,10,4},
 {17,17,17,21,21,27,17}, {17,17,10,4,10,17,17},
 {17,17,10,4,4,4,4}, {31,1,2,4,8,16,31}
};
static const unsigned char font_digits[10][7] = {
 {14,17,19,21,25,17,14}, {4,12,4,4,4,4,14},
 {14,17,1,2,4,8,31}, {30,1,1,14,1,1,30},
 {2,6,10,18,31,2,2}, {31,16,16,30,1,1,30},
 {14,16,16,30,17,17,14}, {31,1,2,4,8,8,8},
 {14,17,17,14,17,17,14}, {14,17,17,15,1,1,14}
};
/* The one symbol outside the alphabet: the author credit needs an at-sign,
   drawn as a ring around a small a with the tail closing the bottom. */
static const unsigned char font_at[7] = {14,17,23,21,23,16,14};
/* Direction arrows reuse four control codes, so no letter slot is spent and
   every on-screen hint can name the pad instead of the word ARROWS. */
static const unsigned char font_arrow_up[7]    = {4,14,31,4,4,4,4};
static const unsigned char font_arrow_down[7]  = {0,4,4,4,31,14,4};
static const unsigned char font_arrow_left[7]  = {0,8,12,31,12,8,0};
static const unsigned char font_arrow_right[7] = {0,2,6,31,6,2,0};
#define GLYPH_UP "\x18"
#define GLYPH_DOWN "\x19"
#define GLYPH_LEFT "\x1A"
#define GLYPH_RIGHT "\x1B"
#define GLYPH_UD "\x18\x19"
#define GLYPH_LR "\x1B\x1A"
#define GLYPH_ALL "\x18\x19\x1B\x1A"
#endif
