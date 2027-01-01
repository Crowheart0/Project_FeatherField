#include <stddef.h>
void *memcpy(void *dst,const void *src,size_t n) { unsigned char *d=dst; const unsigned char *s=src; while(n--)*d++=*s++;return dst; }
void *memset(void *dst,int c,size_t n) { unsigned char *d=dst; while(n--)*d++=(unsigned char)c;return dst; }
void __aeabi_memcpy(void *d,const void *s,size_t n) {memcpy(d,s,n);}
void __aeabi_memcpy4(void *d,const void *s,size_t n) {memcpy(d,s,n);}
void __aeabi_memclr(void *d,size_t n) {memset(d,0,n);}
void __aeabi_memclr4(void *d,size_t n) {memset(d,0,n);}
