"""Original deterministic pixel landscapes; standard Python, no asset downloads."""
from pathlib import Path

W, H = 240, 80


class Canvas:
    def __init__(self):
        self.p = [(0, 0, 0)] * (W * H)

    def dot(self, x, y, color):
        if 0 <= x < W and 0 <= y < H:
            self.p[y * W + x] = color

    def rect(self, x, y, w, h, color):
        for yy in range(max(0, y), min(H, y + h)):
            for xx in range(max(0, x), min(W, x + w)):
                self.dot(xx, yy, color)

    def ellipse(self, x, y, rx, ry, color):
        for yy in range(-ry, ry + 1):
            for xx in range(-rx, rx + 1):
                if xx * xx * ry * ry + yy * yy * rx * rx <= rx * rx * ry * ry:
                    self.dot(x + xx, y + yy, color)

    def line(self, x, y, x2, y2, color):
        dx, dy = abs(x2 - x), -abs(y2 - y)
        sx, sy = (1 if x < x2 else -1), (1 if y < y2 else -1)
        err = dx + dy
        while True:
            self.dot(x, y, color)
            if (x, y) == (x2, y2):
                break
            e = 2 * err
            if e >= dy:
                err += dy
                x += sx
            if e <= dx:
                err += dx
                y += sy

    def gradient(self, top, bottom):
        for y in range(H):
            c = tuple((a * (H - y) + b * y) // H for a, b in zip(top, bottom))
            self.rect(0, y, W, 1, c)


def random_values(seed):
    while True:
        seed = (seed * 1664525 + 1013904223) & 0xFFFFFFFF
        yield seed >> 8


def forest():
    c = Canvas()
    c.gradient((144, 179, 155), (224, 214, 159))
    c.ellipse(179, 19, 14, 14, (241, 222, 164))
    # Distant trunks and canopy, with a lit clearing on the right.
    for x in [8, 37, 76, 112, 141, 224]:
        c.rect(x, 0, 5, 67, (126, 157, 133))
        c.line(x + 2, 29, x - 12, 13, (126, 157, 133))
        c.ellipse(x + 4, 2, 26, 18, (118, 153, 124))
    for x in [17, 89, 225]:
        c.rect(x, 4, 8, 76, (73, 103, 83))
        c.rect(x + 5, 7, 2, 65, (111, 131, 98))
        c.line(x + 4, 41, x - 17, 21, (73, 103, 83))
        c.line(x + 3, 34, x + 24, 10, (73, 103, 83))
    c.ellipse(11, 4, 51, 15, (55, 91, 73))
    c.ellipse(79, -3, 50, 17, (69, 106, 79))
    c.ellipse(226, 5, 35, 21, (59, 99, 75))
    for x, y in [(12, 4), (34, 6), (81, 2), (105, 1), (223, 10)]:
        c.ellipse(x, y, 10, 3, (104, 138, 86))
    c.ellipse(46, 85, 116, 25, (100, 137, 94))
    c.ellipse(222, 92, 116, 32, (77, 115, 83))
    c.ellipse(148, 85, 68, 16, (175, 176, 115))
    r = random_values(7)
    for _ in range(105):
        x, y = next(r) % W, 61 + next(r) % 19
        c.rect(x, y, 2, 1, [(146, 162, 105), (53, 91, 72), (211, 196, 123)][next(r) % 3])
    for x in [4, 99, 232]:
        for dx in [-7, -4, 0, 4, 7]:
            c.line(x, 79, x + dx, 68 + abs(dx), (44, 81, 66))
    return c


def wetland():
    c = Canvas()
    c.gradient((152, 187, 192), (225, 219, 180))
    c.ellipse(178, 17, 13, 13, (250, 228, 177))
    c.ellipse(56, 16, 26, 3, (210, 220, 206))
    c.ellipse(73, 14, 16, 4, (210, 220, 206))
    c.ellipse(219, 32, 70, 13, (134, 166, 151))
    c.ellipse(35, 40, 87, 13, (118, 155, 143))
    c.rect(0, 43, W, 37, (112, 162, 169))
    for y in range(46, 80, 5):
        c.rect(0, y, W, 1, (136, 177, 177))
        c.rect(159 - (y - 45), y, 38 + (y - 45), 1, (210, 210, 162))
    r = random_values(19)
    for _ in range(66):
        x, y = next(r) % W, 46 + next(r) % 34
        c.rect(x, y, 3 + next(r) % 11, 1, (170, 193, 183))
    c.ellipse(-8, 80, 80, 18, (76, 118, 99))
    c.ellipse(241, 81, 40, 18, (75, 112, 88))
    for x in [4, 13, 25, 32, 215, 224, 237]:
        height = 25 + next(r) % 16
        c.line(x, 79, x - 3, 79 - height, (73, 102, 74))
        c.rect(x - 5, 75 - height, 4, 10, (111, 92, 59))
        c.line(x, 76, x + 7, 57, (81, 116, 77))
        c.line(x, 76, x - 10, 61, (81, 116, 77))
    for x, y in [(86, 69), (111, 59), (194, 74)]:
        c.ellipse(x, y, 7, 2, (80, 131, 105))
        c.rect(x, y - 2, 2, 2, (231, 211, 169))
    return c


def meadow():
    c = Canvas()
    c.gradient((171, 181, 190), (237, 218, 173))
    c.ellipse(178, 18, 14, 14, (249, 228, 170))
    c.ellipse(43, 19, 23, 3, (222, 220, 205))
    c.ellipse(58, 15, 15, 4, (222, 220, 205))
    c.ellipse(31, 64, 117, 29, (153, 168, 127))
    c.ellipse(209, 72, 137, 36, (174, 177, 119))
    c.ellipse(37, 94, 172, 43, (192, 181, 109))
    c.ellipse(248, 94, 129, 39, (156, 164, 96))
    r = random_values(31)
    for _ in range(130):
        x, y = next(r) % W, 53 + next(r) % 27
        h = 1 + (y - 48) // 7
        c.line(x, y, x + 1, y - h, (122, 145, 88))
        if next(r) % 4 == 0:
            col = [(236, 217, 153), (221, 191, 132), (149, 126, 140)][next(r) % 3]
            c.rect(x, y - h - 1, 2, 2, col)
    for x in [5, 12, 28, 226, 236]:
        c.line(x, 80, x - 3, 58, (90, 119, 76))
        for yy in range(58, 68, 3):
            c.line(x - 3, yy, x - 7, yy - 3, (142, 124, 67))
            c.line(x - 3, yy, x + 1, yy - 3, (142, 124, 67))
    return c


def sea_open():
    c = Canvas()
    c.gradient((120, 160, 195), (225, 221, 190))
    c.ellipse(170, 20, 16, 16, (252, 240, 200))
    c.ellipse(50, 18, 26, 4, (205, 215, 225))
    c.rect(0, 44, W, 36, (60, 110, 150))
    for y in range(46, 80, 4):
        c.rect(0, y, W, 1, (90, 140, 170))
    r = random_values(23)
    for _ in range(70):
        x, y = next(r) % W, 46 + next(r) % 34
        c.rect(x, y, 4 + next(r) % 12, 1, (140, 175, 195))
    for x, y in [(40, 40), (52, 36), (64, 41), (198, 39), (210, 43), (222, 37)]:
        c.rect(x, y, 5, 2, (15, 20, 25))
        c.rect(x + 4, y - 2, 1, 4, (15, 20, 25))
    return c


def sea_islet():
    c = Canvas()
    c.gradient((118, 158, 192), (226, 219, 184))
    c.ellipse(60, 16, 15, 15, (252, 236, 195))
    c.ellipse(200, 20, 24, 4, (200, 214, 222))
    c.rect(0, 42, W, 38, (52, 108, 148))
    r = random_values(31)
    for _ in range(60):
        x, y = next(r) % W, 44 + next(r) % 36
        c.rect(x, y, 4 + next(r) % 10, 1, (120, 160, 185))
    c.ellipse(150, 66, 34, 16, (94, 78, 60))
    c.ellipse(150, 60, 28, 12, (150, 130, 105))
    c.ellipse(150, 56, 20, 8, (230, 226, 215))
    for dx in [-10, -2, 6]:
        c.rect(150 + dx, 50, 4, 2, (250, 250, 245))
        c.rect(150 + dx + 4, 48, 1, 2, (90, 60, 20))
    return c


def sea_night():
    c = Canvas()
    c.gradient((16, 22, 46), (70, 60, 80))
    c.ellipse(180, 26, 12, 12, (235, 230, 200))
    c.ellipse(183, 23, 10, 10, (26, 32, 58))
    r = random_values(47)
    for _ in range(45):
        x, y = next(r) % W, next(r) % 30
        c.dot(x, y, (220, 220, 215))
    c.rect(0, 52, W, 28, (14, 26, 44))
    for y in range(54, 80, 5):
        c.rect(0, y, W, 1, (30, 48, 70))
    for _ in range(50):
        x, y = next(r) % W, 54 + next(r) % 26
        c.rect(x, y, 4 + next(r) % 9, 1, (52, 72, 95))
    return c


def generate(out):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    landscapes = [forest(), wetland(), meadow(), sea_open(), sea_islet(), sea_night()]
    with (out / "backgrounds.h").open("w", encoding="ascii") as f:
        f.write("/* Generated from original procedural pixel art. */\n")
        f.write("static const unsigned short backgrounds[6][19200] = {\n")
        for c in landscapes:
            f.write("{\n")
            values = [(r >> 3) | ((g >> 3) << 5) | ((b >> 3) << 10) for r, g, b in c.p]
            for i in range(0, len(values), 24):
                f.write(",".join(str(n) for n in values[i:i + 24]) + ",\n")
            f.write("},\n")
        f.write("};\n")
    for name, c in zip(["woodland", "wetland", "meadow", "sea-open", "sea-islet", "sea-night"], landscapes):
        (out / (name + ".ppm")).write_bytes(b"P6\n240 80\n255\n" + bytes(v for rgb in c.p for v in rgb))


if __name__ == "__main__":
    import sys
    generate(sys.argv[1] if len(sys.argv) > 1 else "build/game_assets")
