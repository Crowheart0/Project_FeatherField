#include "rules.h"
#include "walk_upgrade.h"
#include <stdio.h>
static void note(const char *id,int pass){printf("%s %s\n",id,pass?"PASS":"FAIL");}
int main(void){return walk_upgrade_cases(note);}
