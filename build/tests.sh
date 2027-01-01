#!/bin/bash
cd "/mnt/d/files/OS/final/524030910003_王练文_Project/524030910003_王练文_Project"
for t in game_rules_test field_flow_test watch_render_test; do
  gcc -std=c99 -O2 -funsigned-char -Ibuild/game_assets "tests/$t.c" src/game/rules.c -o "build/$t.exe" 2>build/cc.log
  if [ -s build/cc.log ]; then echo "$t BUILD-ERROR"; head -3 build/cc.log; fi
  if "./build/$t.exe" >/dev/null 2>&1; then echo "$t PASS"; else echo "$t FAIL"; fi
done
gcc -std=c99 -O2 -funsigned-char -Ibuild/game_assets tests/field_activity_test.c -o build/fa.exe 2>build/cc2.log
if "./build/fa.exe" >/dev/null 2>&1; then echo "field_activity_test PASS"; else echo "field_activity_test FAIL"; head -3 build/cc2.log; fi
