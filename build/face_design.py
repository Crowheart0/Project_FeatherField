"""Design the three 16x16 OLD FEN portrait grids and preview them."""
from PIL import Image

W = H = 16
PAL = {
    0: (23, 24, 19),      # inner mat
    1: (5, 8, 9),         # ink
    2: (24, 19, 14),      # skin
    3: (18, 13, 10),      # skin shade
    4: (24, 25, 24),      # beard white
    5: (15, 17, 16),      # beard dark
    6: (9, 14, 19),       # oilskin hat
}


def blank():
    return [[0] * W for _ in range(H)]


def rect(g, x, y, w, h, c):
    for yy in range(y, y + h):
        for xx in range(x, x + w):
            if 0 <= xx < W and 0 <= yy < H:
                g[yy][xx] = c


def px(g, x, y, c):
    if 0 <= x < W and 0 <= y < H:
        g[y][x] = c


def head(expr):
    g = blank()
    # sou'wester: rounded crown, wide slab brim, shadow under the brim
    rect(g, 6, 0, 4, 1, 6)
    rect(g, 4, 1, 8, 1, 6)
    rect(g, 3, 2, 10, 1, 6)
    rect(g, 2, 3, 12, 1, 6)
    rect(g, 1, 4, 14, 1, 6)
    rect(g, 1, 5, 14, 1, 1)          # brim shadow
    px(g, 1, 4, 1); px(g, 14, 4, 1)  # brim tips
    rect(g, 5, 2, 6, 1, 5)           # hat band
    # forehead, face, temples
    rect(g, 3, 6, 10, 1, 3)
    rect(g, 2, 7, 12, 3, 2)
    rect(g, 2, 7, 1, 3, 3); rect(g, 13, 7, 1, 3, 3)
    rect(g, 3, 10, 10, 1, 2)
    # jaw taper and ears
    rect(g, 4, 13, 8, 1, 2)
    px(g, 1, 8, 2); px(g, 1, 9, 2); px(g, 14, 8, 2); px(g, 14, 9, 2)
    # nose
    rect(g, 7, 9, 2, 2, 3); px(g, 7, 11, 1); px(g, 8, 11, 1)
    # salt side whiskers
    rect(g, 2, 10, 1, 3, 4); rect(g, 13, 10, 1, 3, 4)
    # moustache, mouth, chin beard
    rect(g, 4, 11, 8, 1, 4)
    rect(g, 4, 14, 8, 1, 4)
    if expr == 1:                     # warm: raised brows, up-turned mouth
        px(g, 4, 4, 0); px(g, 11, 4, 0)
        rect(g, 4, 6, 2, 1, 5); rect(g, 10, 6, 2, 1, 5)
        px(g, 3, 5, 5); px(g, 12, 5, 5)
        px(g, 4, 9, 1); px(g, 5, 9, 1); px(g, 10, 9, 1); px(g, 11, 9, 1)
        px(g, 4, 8, 2); px(g, 11, 8, 2)
        rect(g, 6, 12, 4, 1, 1)
        px(g, 5, 11, 1); px(g, 10, 11, 1)
        px(g, 2, 10, 3); px(g, 13, 10, 3)
    elif expr == 2:                   # keen: lowered brows, narrow mouth, pipe
        rect(g, 4, 7, 2, 1, 5); rect(g, 10, 7, 2, 1, 5)
        px(g, 6, 6, 5); px(g, 9, 6, 5)
        px(g, 4, 9, 1); px(g, 5, 9, 1); px(g, 10, 9, 1); px(g, 11, 9, 1)
        rect(g, 6, 12, 4, 1, 1)
    else:                             # quiet
        rect(g, 4, 6, 2, 1, 4); rect(g, 10, 6, 2, 1, 4)
        px(g, 4, 9, 1); px(g, 5, 9, 1); px(g, 10, 9, 1); px(g, 11, 9, 1)
        px(g, 4, 8, 2); px(g, 11, 8, 2)
        rect(g, 6, 12, 4, 1, 1)
    return g


grids = [head(0), head(1), head(2)]
S = 8
img = Image.new("RGB", (W * S * 3 + 40, H * S + 20), (12, 13, 12))
for n, g in enumerate(grids):
    for y in range(H):
        for x in range(W):
            r, gg, b = PAL[g[y][x]]
            c = (r * 255 // 31, gg * 255 // 31, b * 255 // 31)
            for dy in range(S):
                for dx in range(S):
                    img.putpixel((10 + n * (W * S + 10) + x * S + dx, 10 + y * S + dy), c)
img.save("build/faces-design.png")

with open("build/faces_gen.txt", "w") as f:
    for name, g in zip(["quiet", "warm", "keen"], grids):
        f.write(f"/* {name} */\n")
        for row in g:
            f.write('    "' + "".join(str(v) for v in row) + '",\n')
        f.write("\n")
print("design written")
