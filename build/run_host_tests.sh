cd '/mnt/d/files/OS/final/524030910003_王练文_Project/524030910003_王练文_Project'
for t in game_rules_test ecology_test sea_rules_test sea_render_test ui_pages_render_test watch_render_test exit_prompt_test field_flow_test field_activity_test; do
  gcc -std=c99 -O2 -Wall -Wextra -Werror -Isrc/game -Ibuild/game_assets tests/$t.c src/game/rules.c -o build/$t 2>/tmp/err_$t && ./build/$t || { echo FAILED $t; head -5 /tmp/err_$t; }
done
