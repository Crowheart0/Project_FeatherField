cd '/mnt/d/files/OS/final/524030910003_王练文_Project/524030910003_王练文_Project'
for t in sea_render_test ui_pages_render_test watch_render_test; do gcc -std=c99 -O2 -Isrc/game -Ibuild/game_assets tests/$t.c src/game/rules.c -o build/$t 2>/tmp/err_$t && ./build/$t || { echo FAILED $t; head -4 /tmp/err_$t; }; done
