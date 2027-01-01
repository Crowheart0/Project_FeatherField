#include <stdio.h>
#include "../src/game/species_data.h"

int main(void) {
    for (unsigned i = 0; i < SPECIES_COUNT; i++)
        printf("%2u cost=%u  %s\n", i, birds[i].cost, birds[i].name);
    return 0;
}
