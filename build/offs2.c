#include <stdio.h>
#include <stddef.h>
#include "gba.h"
int main(){printf("Gba=%zu ewram=%zu iwram=%zu sizeof=%zu\n",offsetof(Gba,r)/4,offsetof(Gba,ewram),offsetof(Gba,iwram),sizeof(Gba));return 0;}
