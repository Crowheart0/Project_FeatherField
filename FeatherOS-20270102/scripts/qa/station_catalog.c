/* Export values from the actual linked rules. No offsets maintained by hand. */
#include <stddef.h>
#include <stdio.h>
#include "rules.h"
#include "field_activity.h"
#define OFF(k) printf("\"" #k "\":%u,", (unsigned)(offsetof(GameState,k)/sizeof(uint32_t)))
int main(void) {
    printf("{\"word\":{");
    OFF(magic);OFF(unlocked);OFF(region_seen);OFF(behavior);OFF(seasonal);OFF(trail_marks);
    OFF(request_on);OFF(request_alt);OFF(request_ready);OFF(request_done);
    OFF(hide_found);OFF(friends);OFF(assist);OFF(season);OFF(region);
    printf("\"words\":%u},\"maps\":[",(unsigned)(sizeof(GameState)/4));
    for(unsigned m=0;m<12;m++){
        printf("%s{\"targets\":[%u,%u],\"rows\":[",m?",":"",bond_target(m,0),bond_target(m,1));
        for(unsigned j=0;j<9;j++){
            unsigned id=region_species(m,j);
            printf("%s[%u,\"%s\",%u,%u",j?",":"",id,birds[id].name,birds[id].cost,birds[id].preferred);
            for(unsigned t=0;t<3;t++) {
                int open=birds[id].cost!=3 || birds[id].preferred==t;
                printf(",%u",open?((1u<<species_activity(id,j/3,t))|(1u<<FIELD_FLUTTER)):0u);
            }
            printf("]");
        }
        printf("]}");
    }
    printf("]}\n");
    return 0;
}
