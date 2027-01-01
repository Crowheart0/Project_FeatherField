#include <stdio.h>
#define GAME_RULES_KERNEL 1
#include "../tests/game_rules_test.c"

int main(void) {
    GameState g;
    rules_init(&g);
    perched_input(&g, KEY_START);
    g.habitat = 1; g.selection = 1;
    perched_input(&g, KEY_A); press_at(&g, 0);
    press_at(&g, rules_focus_start(&g));
    printf("after enter: phase=%u msg=%u stage=%u follow=%u energy=%u\n",
           g.phase, g.message, g.focus_stage, g.follow_left, g.energy);
    press_at(&g, 0); press_at(&g, 0);
    perched_input(&g, KEY_A); press_at(&g, rules_focus_start(&g));
    perched_input(&g, KEY_B);
    printf("after cancel: phase=%u msg=%u energy=%u\n", g.phase, g.message, g.energy);
    perched_input(&g, KEY_A); press_at(&g, rules_focus_start(&g));
    for (unsigned step = 84; step; step--) {
        unsigned old_pos = g.focus_pos;
        for (unsigned frame = 1; frame < FOCUS_PERIOD; frame++) {
            if (rules_tick(&g, 0) || g.follow_left != step || g.focus_pos != old_pos)
                printf("tick broke at step=%u frame=%u follow=%u pos=%u/%u\n",
                       step, frame, g.follow_left, g.focus_pos, old_pos);
        }
        if (!rules_tick(&g, 0)) printf("final tick of step %u did not report\n", step);
        if (step > 1 && !(g.phase == FOCUS && g.focus_stage == 1 && g.focus_pos != old_pos))
            printf("step %u left phase=%u stage=%u pos=%u\n", step, g.phase, g.focus_stage, g.focus_pos);
    }
    printf("after escape: phase=%u msg=%u energy=%u stage=%u\n",
           g.phase, g.message, g.energy, g.focus_stage);
    return 0;
}
