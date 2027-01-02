/* Standalone helper checks: gcc -std=c99 -Wall -Wextra -Werror
 * tests/field_activity_test.c -o /tmp/field-activity-test */
#include <stdio.h>
#include <string.h>
#include "../src/game/rules.h"
#include "../src/game/species_data.h"
#include "../src/game/field_activity.h"
#define CHECK(x) do { if (!(x)) { fprintf(stderr,"FAIL line %u: %s\n",(unsigned)__LINE__,#x); return 1; } } while (0)

static int activities(void) {
    GameState g={0};
    g.day=1;
    CHECK(field_activity(&g)==FIELD_SING); /* Dawn robin sings. */
    g.habitat=1;g.time=1;
    CHECK(field_activity(&g)==FIELD_FORAGE); /* Noon duck feeds. */
    g.habitat=0;g.time=1;
    CHECK(field_activity(&g)==FIELD_REST); /* Same robin rests at noon. */
    unsigned styles=0;
    for(unsigned region=0;region<REGION_COUNT;region++)
        for(unsigned slot=0;slot<9;slot++) for(unsigned time=0;time<3;time++) {
            g.region=region;g.habitat=slot/3;g.selection=slot%3;g.time=time;
            unsigned action=field_activity(&g);
            CHECK(action<=FIELD_FLUTTER);styles|=1u<<action;
            CHECK(field_activity_cue(&g)[0]);
            CHECK(field_focus_lead(&g)>=6 && field_focus_lead(&g)<=10);
            for(unsigned tick=0;tick<512;tick+=13) {
                g.idle_ticks=tick;
                CHECK(field_activity(&g)==action);
                CHECK(field_activity_beat(&g)<8);
            }
        }
    CHECK(styles==15);
    return 0;
}

static int search_geometry(void) {
    GameState g={0};
    /* Bird anchor projects to (120 + dx, 56 + dy). Compare every screen
       coordinate to the two actual circles, including the dark corners. */
    for(int y=-8;y<108;y++) for(int x=-8;x<248;x++) {
        g.bird_x=x-120;g.bird_y=y-56;
        int left=x-86,right=x-154,dy=y-50;
        int inside=(left*left+dy*dy<=46*46)||(right*right+dy*dy<=46*46);
        CHECK(field_search_visible(&g)==inside);
        unsigned direction=field_search_direction(&g);
        CHECK(inside ? direction==0 : direction!=0);
        CHECK(field_search_hint(&g)[0]);
        /* Following the guidance must reveal an off-screen subject. */
        GameState camera=g;
        for(unsigned step=0;step<40 && !field_search_visible(&camera);step++) {
            direction=field_search_direction(&camera);
            if(direction==KEY_LEFT) camera.camera_x-=12;
            else if(direction==KEY_RIGHT) camera.camera_x+=12;
            else if(direction==KEY_UP) camera.camera_y-=8;
            else if(direction==KEY_DOWN) camera.camera_y+=8;
            else CHECK(0);
        }
        CHECK(field_search_visible(&camera));
    }
    /* The old rectangular gate accepted this invisible corner. */
    g.bird_x=80;g.bird_y=34;
    CHECK(!field_search_visible(&g));
    return 0;
}

static int familiarity_and_purity(void) {
    GameState g={0};int x=999,y=999;
    g.region=1;g.habitat=1;g.selection=1;g.day=2;g.time=1;
    g.bird_x=190;g.bird_y=39;g.random_state=0x12345678;
    CHECK(!field_familiar(&g));
    field_search_camera(&g,&x,&y);CHECK(x==0 && y==0);
    g.region_seen[0]=1u<<4;CHECK(!field_familiar(&g));
    g.region_seen[1]=1u<<3;CHECK(!field_familiar(&g));
    g.region_seen[1]|=1u<<4;CHECK(field_familiar(&g));
    GameState original=g;
    field_search_camera(&g,&x,&y);
    CHECK(x!=0 && y!=0);
    CHECK(memcmp(&g,&original,sizeof g)==0);
    g.camera_x=x;g.camera_y=y;
    CHECK(field_search_visible(&g));
    original=g;
    (void)field_activity(&g);(void)field_activity_beat(&g);(void)field_activity_cue(&g);
    (void)field_search_visible(&g);(void)field_search_direction(&g);(void)field_search_hint(&g);
    (void)field_familiar(&g);(void)field_focus_lead(&g);
    CHECK(memcmp(&g,&original,sizeof g)==0);
    return 0;
}

int main(void) {
    if(activities() || search_geometry() || familiarity_and_purity()) return 1;
    puts("PASS: encounter activity, circular search, directions, familiar revisits, pure state");
    return 0;
}
