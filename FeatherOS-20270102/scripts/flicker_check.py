#!/usr/bin/env python3
"""Verify the wardrobe incremental repaint, the standing-player hat stability,
and the Nanhui/JIU rename, using only real QEMU screenshots."""
import sys, time
from pathlib import Path
from PIL import Image, ImageChops
from qemu_session import Session, ROOT

def diff_box(a, b):
    d = ImageChops.difference(a.convert('RGB'), b.convert('RGB'))
    return d.getbbox()

def changed_points(a, b):
    d = ImageChops.difference(a.convert('RGB'), b.convert('RGB'))
    pts = [(x, y) for y in range(d.size[1]) for x in range(d.size[0])
           if d.getpixel((x, y)) != (0, 0, 0)]
    # Kernel LCD mapping: column = 20 + 2.5*game_x, row = 36 + 2.5*game_y.
    return [((x - 20) * 2 // 5, (y - 36) * 2 // 5) for x, y in pts]

def main():
    out = ROOT/'tests/flicker-check'
    out.mkdir(parents=True, exist_ok=True)
    with Session(out) as s:
        s.until(lambda: 'SELFTEST failures=' in s.log())
        s.until(lambda: s.stats().get('phase') == 0)
        # Title -> wardrobe.
        s.tap_to_phase('ret', 11)
        time.sleep(.3)
        a = Image.open(s.screenshot('wardrobe-a.ppm')).convert('RGB')
        # Value change on the active row (gender): mirror + one row only.
        s.press('right')
        time.sleep(.3)
        b = Image.open(s.screenshot('wardrobe-b.ppm')).convert('RGB')
        # Row change (down): two rows, no mirror.
        s.press('down')
        time.sleep(.3)
        c = Image.open(s.screenshot('wardrobe-c.ppm')).convert('RGB')
        a.save(out/'wardrobe-a.png'); b.save(out/'wardrobe-b.png'); c.save(out/'wardrobe-c.png')
        # Value change may only touch the mirror (x6..93, y31..130) and the
        # active row text (x100..232, y28..48). No full-screen repaint.
        pts_ab = changed_points(a, b)
        mirror_ok = all((6 <= x <= 93 and 31 <= y <= 130) or
                        (100 <= x <= 232 and 28 <= y <= 48) for x, y in pts_ab)
        header_ok = a.crop((0, 0, 240, 25)).tobytes() == b.crop((0, 0, 240, 25)).tobytes()
        footer_ok = a.crop((0, 145, 240, 160)).tobytes() == b.crop((0, 145, 240, 160)).tobytes()
        # Row change may only touch the two row boxes (x100..232, y28..94).
        pts_bc = changed_points(b, c)
        rows_ok = all(100 <= x <= 233 and 27 <= y <= 95 for x, y in pts_bc)
        # Exit to map and stand still; sample the player head three times.
        s.tap_to_phase('ret', 12)
        s.tap_to_phase('ret', 7)
        time.sleep(.5)
        st = s.state()
        px, py = 8 + 16 * st['map_x'], 30 + 14 * st['map_y']
        crops = []
        for i in range(3):
            im = Image.open(s.screenshot(f'map-{i}.ppm')).convert('RGB')
            crops.append(im.crop((px - 8, py - 18, px + 8, py + 1)))
            time.sleep(.25)
        hat_stable = crops[0].tobytes() == crops[1].tobytes() == crops[2].tobytes()
        crops[0].save(out/'head.png')
        print(f'wardrobe value-change changed pixels: {len(pts_ab)}  mirror_ok={mirror_ok} header_same={header_ok} footer_same={footer_ok}')
        print(f'wardrobe row-change changed pixels: {len(pts_bc)}  rows_only={rows_ok}')
        print(f'hat_stable_across_3_frames: {hat_stable}')
        if not (mirror_ok and rows_ok and header_ok and footer_ok and hat_stable):
            raise SystemExit(1)
    rom = (ROOT/'build/feather.gba').read_bytes()
    for name in [b'NANHUI', b'JIU', b'DONGTAN FLATS']:
        if name not in rom:
            print(f'MISSING ROM STRING: {name}')
            raise SystemExit(1)
    print('ROM strings OK: NANHUI / JIU / DONGTAN FLATS')
    print('FLICKER-CHECK PASS')

if __name__ == '__main__':
    main()
