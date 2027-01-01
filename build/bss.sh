#!/bin/bash
cd "/mnt/d/files/OS/final/524030910003_王练文_Project/524030910003_王练文_Project"
CF="-mcpu=arm7tdmi -marm -O2 -std=c99 -ffreestanding -fno-builtin -fno-common -nostdlib -I build/game_assets"
arm-none-eabi-gcc $CF -c src/game/game.c -o /tmp/g.o
arm-none-eabi-gcc $CF -c src/game/rules.c -o /tmp/r.o
echo "== game.o bss =="
arm-none-eabi-size -A /tmp/g.o | awk '$1==".bss"{print $2}'
echo "== rules.o bss =="
arm-none-eabi-size -A /tmp/r.o | awk '$1==".bss"{print $2}'
echo "== biggest bss symbols =="
arm-none-eabi-nm -S --size-sort /tmp/g.o /tmp/r.o | awk '$3=="b"||$3=="B"{print $2, $4}' | tail -12
