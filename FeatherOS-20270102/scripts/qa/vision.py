#!/usr/bin/python3
"""T33 / T34. Render the actual 240x160 cartridge UI natively, never edit it.

python3 -B scripts/qa/vision.py /new/path [--pl110 /qemu/screendump.ppm ...]
Only PL110 checks use QEMU evidence. No recording or save file is needed.
"""
import argparse
import array
import ast
from collections import Counter, defaultdict
import csv
from functools import cache
import gzip
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
MODES = ("normal", "gray", "protan", "deutan", "tritan")
# Machado et al. at severity 1.0, in linear RGB. Source linked in the report.
MATRICES = (
    ((.152286, 1.052583, -.204868), (.114503, .786281, .099216), (-.003882, -.048116, 1.051998)),
    ((.367322, .860646, -.227968), (.280085, .672501, .047413), (-.011820, .042940, .968881)),
    ((1.255528, -.076749, -.178779), (-.078411, .930809, .147602), (.004733, .691367, .303900)),
)
ARROWS = dict(zip(range(24, 28), "↑↓←→"))
SPECIAL = ",'↑↓←→"
FRAME = 240 * 160 * 2
EXTRA = r"""
int main(void){
    volatile GameState *g=&game_state;
    rules_init(g);
    g->phase=ABOUT;
    for(unsigned i=0;i<=1;i++){g->about_gift=i;page("about",i);redraw();}
    g->phase=TUTORIAL;
    for(unsigned i=0;i<6;i++){
        g->tutorial_page=i;page("tutorial",i);redraw();
    }
    for(unsigned m=0;m<12;m++){
        unsigned bit=1u<<m;
        rules_init(g);g->phase=FIELD_BOOK;g->book_page=2;g->book_region=m;
        for(unsigned st=0;st<4;st++){
            g->request_done=(st&1)?bit:0;g->hide_found=(st&2)?bit:0;
            page("gates",m*4+st);redraw();
        }
        g->phase=TEAM_PICK;g->crew_cursor=m;
        for(unsigned st=0;st<3;st++){
            g->crew=st?bit:0;g->squad_draft=st==2?bit:0;
            page("crew",m*3+st);redraw();
        }
        g->phase=FIELD_BOOK;g->book_page=1;g->trail_marks=bit;
        page("stamped",m);redraw();
        for(unsigned j=0;j<39;j++)g->behavior[j]=behavior_possible(j);
        page("complete",m);redraw();
    }
    rules_init(g);g->phase=FIELD_BOOK;
    g->last_id=1;g->photo[0]=3;g->behavior[0]=1;
    g->last_print=g->prints[0][0]=(PhotoPrint){3,0x14a5294,120+56*256};
    page("latest",0);redraw();
    g->photo_detail=1;g->photo_mode=PRINT_LAST;
    for(unsigned imp=0;imp<4;imp++){
        g->improved=(imp&1?2:0)|(imp&2?8:0);
        page("detailhint",imp);redraw();
    }
    rules_init(g);g->phase=SEAWATCH;g->sea_day=1;g->sea_route=1;g->deck_hint=1;
    for(unsigned k=1;k<SEA_FLOCK;k++)g->flock[k].state=SEA_GONE;
    g->flock[0].x=SEA_CENTER_X*16;g->flock[0].state=SEA_MARK;g->flock[0].species=30;
    for(unsigned i=0;i<4;i++){
        g->scope=i/2;
        g->flock[0].y=SEA_CENTER_Y+(i%2?1:-1)*(sea_track_radius(g)+1);
        page("height",i);redraw();
    }
    rules_init(g);g->phase=FRAMING;g->airborne=1;
    g->region=11;g->habitat=1;g->selection=2;g->day=3;g->time=2;
    g->bird_x=g->camera_x=120;g->bird_y=g->camera_y=56;g->follow_left=20;
    page("framing",0);redraw();
    g->phase=FOCUS;g->focus_stage=1;
    for(unsigned misses=0;misses<2;misses++){
        g->focus_misses=misses;
        if(gold_visible()!=(!misses))bad++;
        g->focus_pos=0;
        page(misses?"nogold":"gold",rules_gold_start(g));redraw();
        /* Repaint just the cursor through every position. */
        for(unsigned x=1;x<64;x++){
            g->focus_pos=x;page(misses?"plainmove":"goldmove",rules_gold_start(g));
            focus_cursor(x-1);
        }
    }
    printf("pages=%d text_issues=%d\n",pages,bad);
    return bad!=0;
}
"""


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def replace_once(src, marker, new):
    if src.count(marker) != 1:
        raise ValueError(f"需要复查插桩位置 {marker!r}")
    return src.replace(marker, new)


def compile_suite(root, temp, suite, assets, log):
    qa = root / "scripts/qa"
    # Reuse the existing test loops verbatim. Don't import or run their output code.
    if suite == "extra":
        loop = EXTRA
    else:
        test = qa / ("layout.py" if suite == "Q38" else "story_layout.py")
        literals = [n.value for n in ast.walk(ast.parse(test.read_text()))
                    if isinstance(n, ast.Constant) and isinstance(n.value, str)
                    and "int main(void)" in n.value]
        loop, = literals
        if suite == "STORY-04":
            loop = ("static void frame(const char *s,int i,int save){page(s,i);redraw();}\n"
                    + loop[loop.index("int main(void)"):])
    loop = replace_once(loop, "int main(void){", "int main(void){vision_init();atexit(vision_end);")
    probes = (qa / "layout.c").read_text()
    probes = replace_once(probes, "memset(occupied,", "vision_end();memset(occupied,")
    probes = replace_once(probes, "++pages;", "++pages;vision_index_page();")
    game = (root / "src/game/game.c").read_text()
    game = replace_once(game, "static void text(", "static void vision_raw(")
    game = replace_once(game, "static void number(", (HERE / "vision_probe.h").read_text()
                        + "\nstatic void number(")
    hook = "int w,int h,Color c) {"
    game = replace_once(game, hook, hook + """
        if(w>=5 && h>=7) for(int j=y;j<y+h;j++)for(int i=x;i<x+w;i++)
            if((unsigned)i<240 && (unsigned)j<160)occupied[j*240+i]=0;
    """)
    source = temp / "screen.c"
    source.write_text("#define GAME_PREVIEW\n#include <stdlib.h>\n"
                      "static void vision_end(void),vision_index_page(void);\n"
                      + probes + "\n" + game + "\n" + loop)
    game_dir = root / "src/game"
    exe = temp / "probe"
    subprocess.run(["gcc", "-std=c99", "-O2", "-I", game_dir, "-I", assets, source,
                    game_dir / "rules.c", "-o", exe], cwd=temp, check=True, stderr=log)
    result = subprocess.run([exe], cwd=temp, stdout=subprocess.PIPE, stderr=log, text=True)
    s = result.stdout.strip()
    log.write(f"{suite} {s}\n")
    log.flush()
    if suite == "Q38":
        ok = s.split()[:8] == "833 0 13 1 1 1 114 148".split() and int(s.split()[8]) >= 18
    else:
        ok = s == f"pages={1710 if suite=='STORY-04' else 254} text_issues=0"
    return not result.returncode and ok


def linear(v):
    v /= 255
    return v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4


def srgb(x):
    x = max(0, min(1, x))
    return round(255 * (12.92*x if x <= .0031308 else 1.055*x ** (1/2.4)-.055))


def luminance(rgb):
    return sum(a*b for a, b in zip(rgb, (.2126, .7152, .0722)))


@cache
def colors(v):
    # drivers.c screen_game_rows: zero-fill 3 low bits, no 31 -> 255 rescale.
    orig = tuple((v >> c & 31) << 3 for c in (0, 5, 10))
    rgb = tuple(map(linear, orig))
    mono = (srgb(luminance(rgb)),)*3
    return (orig, mono) + tuple(tuple(srgb(sum(a*b for a, b in zip(row, rgb))) for row in m)
                                for m in MATRICES)


@cache
def light(v):
    return tuple(luminance(map(linear, rgb)) + .05 for rgb in colors(v))


@cache
def ratios(fg, bg):
    return tuple(max(a, b) / min(a, b) for a, b in zip(light(fg), light(bg)))


def expand(image):
    # Source cells cover 2 and 3 output pixels alternately. Avoid tie rounding
    # differences between image libraries at exactly half-pixel boundaries.
    src = image.load()
    result = Image.new("RGB", (600, 400))
    result.putdata([src[(2*x+1)//5, (2*y+1)//5] for y in range(400) for x in range(600)])
    return result


def save_sample(folder, name, pixels):
    # Five rows, all displayed at their actual pixel dimensions (view PNG at 100%).
    panel = Image.new("RGB", (1172, 2130), "#18232a")
    labels = ImageDraw.Draw(panel)
    for m, mode in enumerate(MODES):
        rgb = Image.new("RGB", (240, 160))
        rgb.putdata([colors(v)[m] for v in pixels])
        if not m:
            rgb.save(folder / (name + "-240.png"))
        y = 426*m
        labels.text((8, y+3), f"{mode}    240x160", fill="white")
        labels.text((256, y+3), "300x200 bilinear", fill="white")
        labels.text((564, y+3), "600x400  kernel 2:3 pixel repeat", fill="white")
        panel.paste(rgb, (8, y+20))
        panel.paste(rgb.resize((300, 200), Image.Resampling.BILINEAR), (256, y+20))
        panel.paste(expand(rgb), (564, y+20))
    panel.save(folder / (name + ".png"), compress_level=3)


def masks(path):
    data = path.read_bytes()
    if len(data) != 35*256:
        raise ValueError("字形缓存长度异常")
    return {ARROWS.get(v, chr(v)): data[v*35:(v+1)*35] for v in range(256)}


def as_text(raw):
    return bytes.fromhex(raw).decode("latin1").translate(ARROWS)


def inspect_text(temp, suite, writer, result):
    atlas = masks(temp / "font.bin")
    result["fonts"].add(sha(temp / "font.bin"))
    visible = defaultdict(set)
    with (temp / "text.tsv").open() as a, (temp / "final.tsv").open() as b:
        for row, final in zip(a, b, strict=True):
            n, x, y, scale, fg, raw, hist = row.rstrip("\n").split("\t")
            n, x, y, scale, fg = map(int, (n, x, y, scale, fg))
            text = as_text(raw)
            if not text.strip(" "):
                continue
            clip, changed = map(int, final.split())
            bg = dict(tuple(map(int, item.split(":"))) for item in hist.split(",") if item)
            ink = sum(bg.values())
            result["calls"][suite] += 1
            result["used"].update(text.replace(" ", ""))
            result["unique"].add(text)
            right = x + scale*(len(text.rstrip(" "))*6-1)
            where = f"{suite}/{n} ({x},{y}) {text}"
            if right > result["right"][0]:
                result["right"] = right, where
            if len(text) > len(result["longest"]["text"]):
                result["longest"] = dict(text=text, where=where, right=right)
            if not ink or clip or right > 240 or y < 0 or y+scale*7 > 160:
                result["errors"].append("字形边界或空字串 " + where)
            if ink + clip != scale*scale*sum(sum(atlas[c]) for c in text):
                result["errors"].append("点阵数不符 " + where)
            if changed:
                result["overwritten"]["all" if changed == ink else "partial"] += 1
                result["changed"].append(where)
                if suite != "Q38" or text != "ROBIN - SPECIAL GUEST" or y != 100:
                    result["errors"].append("需复核的笔画覆盖 " + where)
            else:
                visible[n].add(text)
            dominant = max(bg, key=bg.get) if bg else fg
            ratios5 = ratios(fg, dominant)
            if ink and changed < ink:
                result["tone"]["light" if light(dominant)[0] >= .5 else "dark"] += 1
                for mode, ratio in zip(MODES, ratios5):
                    if ratio < 3:
                        result["below3"][mode] += 1
                    if ratio < 4.5:
                        result["below45"][mode] += 1
                if min(ratios5) < 4.5:
                    key = (fg, dominant)
                    result["risk"][key] += 1
                    result["examples"].setdefault(key, where)
            writer.writerow([suite, n, x, y, scale, text, raw, right, ink, clip, changed,
                             fg, dominant, bg.get(dominant, 0), *(round(z, 4) for z in ratios5)])
    return atlas, visible


def markers(label, meta, pixels, texts, atlas, checks):
    kind, num = label.split("-")
    num = int(num)
    choice, friends, possible, found, region, mail, lookout, phase = meta

    def get(x, y):
        return pixels[y * 240 + x]

    def shape(name, left, top, w, h, background, expected):
        # Binarize by luminance contrast with an adjacent flat area, not by
        # colour names. 1.5 is a detection threshold, not a legibility grade.
        scores = [ratios(get(left+i % w, top+i // w), background) for i in range(w*h)]
        for mode, values in zip(MODES, zip(*scores)):
            observed = {i for i, r in enumerate(values) if r >= 1.5}
            checks.append((name, mode, observed == expected,
                           min((values[i] for i in expected), default=None)))

    def check_text(name, expected):
        checks.append((name, "text", any(expected in s for s in texts), None))

    if kind in ("album", "empty"):
        for j in range(4):
            x = 8 + 57*j
            if not (possible >> j & 1):
                name, expected = "dash", set(range(25, 32))
            elif not (found >> j & 1):
                name = "box"
                expected = {a + b*8 for a in range(1, 8) for b in range(7)
                            if a in (1, 7) or b in (0, 6)}
            else:
                name = "tick"
                expected = {k+(3+k)*8 for k in range(3)} | {2+k+(5-k)*8 for k in range(6)}
            shape(name, x+3, 111, 8, 7, get(x+1, 109), expected)
    elif kind == "choice":
        for j in range(2):
            expected = {i for i, b in enumerate(atlas["→"]) if b} if j == choice else set()
            y = 81 + j*32
            shape("selected" if expected else "unselected", 15, y, 5, 7, get(14, y), expected)
    elif kind in ("story", "locked"):
        for j in range(3):
            filled = friends >> j & 1
            x, name = 13+72*j, ("heart-full" if filled else "heart-empty")
            rows = (54, 127, 127, 127, 62, 28, 8)
            center = (0, 54, 62, 62, 28, 8, 0)
            expected = {i for i in range(49) if (rows[i//7] >> (i%7)) & 1
                        and (filled or not (center[i//7] >> (i%7)) & 1)}
            shape(name, x, 123, 7, 7, get(x, 121), expected)
            w = (23, 23, 41)[j]
            shape("underline" if filled else "no-line", x+12, 133, w, 1, get(x, 121),
                  set(range(w)) if filled else set())
    elif kind in ("gold", "nogold", "goldmove", "plainmove"):
        present = kind in ("gold", "goldmove")
        expected = {j*6+i for j in range(3) for i in range(j, 6-j)} if present else set()
        check_gap = all(get(x, 120) == get(0, 120) for x in range(240))
        checks.append(("caption-gap", "pixel", check_gap, None))
        shape("notch" if present else "no-notch", 28+3*num, 121, 6, 3, get(20, 121), expected)
    elif kind == "alert":
        check_text("badge", "BADGE")
    elif kind == "clear":
        check_text("restore", "ROBIN - SPECIAL GUEST")
    elif kind == "gates":
        check_text("mail", "ENTER LETTER" if mail >> region & 1 else "MAIL LOCKED")
        check_text("hide", "TAB LOOKOUT" if lookout >> region & 1 else "HIDE NOT FOUND")
    elif kind == "crew":
        check_text("deck", ("AWAITING SIGNATURE", "SIGNED", "ON DECK")[num % 3])
    elif kind == "latest":
        check_text("last", "LAST")
    elif kind == "detailhint":
        check_text("detail", ("TAB LAST", "NEW BEST", "NEW POSE ", "NEW POSE + BEST")[num])
    elif kind in ("stamped", "complete"):
        check_text("stamp", "STAMPED / NEXT" if kind == "stamped" else "STAMPED / ALL LOCAL POSES FOUND")
    elif kind == "height":
        check_text("height", "LOW / MARK ONLY" if num%2 else "HIGH / MARK ONLY")


def scan_frames(temp, suite, atlas, visible, result, pages, checks, samples):
    count = 0
    with (temp / "frames.bin").open("rb") as frames, (temp / "index.tsv").open() as index:
        for count, line in enumerate(index, 1):
            n, label, *meta = line.split()
            raw = frames.read(FRAME)
            if count != int(n) or len(raw) != FRAME:
                raise ValueError("截帧数目与索引不符")
            meta = list(map(int, meta))
            pages.writerow([suite, n, label, *meta, hashlib.sha256(raw).hexdigest()])
            if not label.split("-")[0] in CHECK_PAGES:
                continue
            pixels = array.array("H", raw)
            rows = []
            markers(label, meta, pixels, visible[count], atlas, rows)
            for name, mode, passed, floor in rows:
                checks.writerow([suite, n, label, name, mode, passed, round(floor, 4) if floor else ""])
                result["checks"][name][mode] += 1
                if not passed:
                    result["errors"].append(f"{suite}/{count} {label} {name} {mode}")
            key = sample_key(label, meta)
            if key and key not in result["samples"]:
                result["samples"][key] = f"{suite}/{count}"
                save_sample(samples, key, pixels)
        if frames.read(1):
            raise ValueError("截帧多于索引")
    result["pages"][suite] = count


CHECK_PAGES = {"album", "empty", "choice", "story", "locked", "gold", "nogold", "goldmove",
               "plainmove", "gates", "crew", "stamped", "complete", "latest", "detailhint",
               "height", "title", "tutorial", "field", "alert", "clear", "max", "about"}


def sample_key(label, meta):
    kind, num = label.split("-")
    # Q38 alert/clear repaint only the bottom 62 rows. Do not display the
    # unrelated remainder of the previous probe as a complete gameplay screen.
    if kind in ("title", "locked", "gold", "nogold", "latest", "stamped", "complete", "field"):
        return kind
    if kind == "choice":
        return "choice-" + str(meta[0])
    if label in ("about-1", "detailhint-3", "gates-0", "gates-3", "crew-0", "crew-1", "crew-2",
                 "height-0", "height-1", "tutorial-4", "max-12"):
        return label
    if kind == "story" and meta[1] == 5:
        return "heart"
    if kind == "album" and meta[2] < 15 and meta[2] != meta[3]:
        return "behavior"


def hud_check(root, screen):
    # Compare the real PL110 pixels with the built kernel font, including spaces.
    src = (root / "build/font.h").read_text()
    font = ast.literal_eval(src.split("=", 1)[1].strip().rstrip(";").replace("{", "[").replace("}", "]"))
    keys = ((20, 20, "FEATHER FIELD", (185, 196, 173)),
            (20, 446, "P MUSIC    M EFFECTS    F5 SNAPSHOT    F9 RESTORE", (189, 198, 179)),
            (530, 446, "F10 MONITOR", (189, 198, 179)))
    wrong = 0
    for x, y, text, ink in keys:
        for i, c in enumerate(text):
            rows = font[ord(c)-32]
            if c != " " and not any(rows):
                raise ValueError(f"内核字形缺失 {c}")
            for v, row in enumerate(rows):
                for u in range(5):
                    expected = ink if row & (16 >> u) else (25, 44, 40)
                    wrong += screen.getpixel((x+6*i+u, y+v)) != expected
    return wrong


def nanhui_pages(root):
    # Render these two flat-colour pages independently from the production
    # renderer. A palette-size heuristic cannot detect a missing glyph.
    game = root / "src/game"
    with tempfile.TemporaryDirectory() as tmp:
        source, exe = HERE / "nanhui_book.c", Path(tmp)/"field"
        subprocess.run(["gcc", "-std=c99", "-O2", "-I", game, "-I", root/"build/game_assets",
                        source, game/"rules.c", "-o", exe], check=True)
        data = subprocess.check_output([exe])
    size = 240*160*3
    if len(data) != size*2:
        raise ValueError("南汇手记参照帧不完整")
    return [expand(Image.frombytes("RGB", (240, 160), data[i:i+size])) for i in (0, size)]


def verify_screen(root, path, ordinal, out, result, reference=None):
    with Image.open(path) as screen:
        if screen.size != (640, 480):
            raise ValueError(f"要求 640x480 PL110 原图，收到 {screen.size} {path}")
        original = screen.convert("RGB")
        hud_errors = hud_check(root, original)
        crop = original.crop((20, 36, 620, 436))
    rgb = crop.load()
    small = Image.new("RGB", (240, 160))
    small.putdata([rgb[x*5//2, y*5//2] for y in range(160) for x in range(240)])
    data = small.tobytes()
    changed = sum(a != b for a, b in zip(expand(small).getdata(), crop.getdata()))
    lowbits = sum(v & 7 != 0 for v in data)
    distinct = len(set(small.getdata()))
    key = f"pl110-{ordinal:02d}"
    result["pl110"][key] = dict(input=path.name, sha256=sha(path), changed=changed,
                                 non_rgb555=lowbits, colors=distinct, hud_errors=hud_errors)
    invalid_palette = distinct < 8
    if reference is not None:
        if reference.size != crop.size or reference.mode != "RGB":
            raise ValueError("参照画幅或格式错误")
        mismatch = sum(a != b for a, b in zip(reference.getdata(), crop.getdata()))
        result["pl110"][key]["reference_pixel_errors"] = mismatch
        invalid_palette = distinct != 6 or mismatch != 0
    if changed or lowbits or invalid_palette or hud_errors:
        result["errors"].append(f"PL110 端点或色深异常 {path}")
    else:
        pixels = [r//8 + (g//8<<5) + (b//8<<10) for r,g,b in small.getdata()]
        save_sample(out, key, pixels)
        return pixels


def story_frames(root, play, out, r, atlas):
    # These sidecars are written by STORY-02 from live GameState, separately
    # from screendump. Check their expected states before matching frame pixels.
    for stem, friends, page, choice in (("03-locked", 0, 0, 0), ("08-story", 1, 0, 0),
                                         ("09-choice", 1, 1, 1)):
        state = play / (stem+".json")
        fields = json.loads(state.read_text())
        if [fields[k] for k in ("phase", "friends_0", "bond_page", "bond_choice")] != [25, friends, page, choice]:
            r["errors"].append(f"STORY-02 现场状态不符 {stem}")
        pixels = verify_screen(root, play/(stem+".png"), len(r["pl110"])+1, out, r)
        if pixels is None:
            continue
        rows = []
        markers(stem[3:]+"-0", [choice, friends, 0, 0, 0, 0, 0, 25], pixels, set(), atlas, rows)
        if len(rows) != (10 if page else 30) or not all(x[2] for x in rows):
            r["errors"].append(f"STORY-02 实际画面标记不符合预期 {stem}")
        r["story"][stem] = dict(state_sha256=sha(state), checks=rows)
        # Negative control: wrong choice/heart bits must be rejected in all modes.
        wrong = []
        markers(stem[3:]+"-0", [choice^1, friends^1, 0, 0, 0, 0, 0, 25], pixels, set(), atlas, wrong)
        if {row[1] for row in wrong if not row[2]} != set(MODES):
            r["errors"].append(f"无法识别故意颠倒的标记 {stem}")


def rgb(r, g, b):
    return r | g << 5 | b << 10


def color_label(c):
    return "/".join(str((c >> k) & 31) for k in (0, 5, 10))


def candidate(fg, bg):
    """Evaluate a local foreground swap only. Never rewrite a shared palette."""
    if light(fg)[0] < light(bg)[0]:
        # Green-on-paper can keep its hue. Smaller captions use the dark note ink.
        choices = [rgb(3, 13, 10)] if fg == rgb(10, 20, 13) else []
        choices += [rgb(9, 12, 11), rgb(8, 11, 10), rgb(4, 8, 9)]
    else:
        # Lighter muted captions, then ivory lettering on district banners.
        choices = [rgb(18, 22, 18), rgb(22, 24, 20), rgb(31, 30, 24),
                   rgb(31, 31, 28), rgb(31, 31, 31)]
    for c in choices:
        if min(ratios(c, bg)) >= 4.5:
            return c
    return max([fg] + choices, key=lambda c: min(ratios(c, bg)))


def palette(out, r):
    table = []
    estimate = Counter()
    with (out/"palette.csv").open("x", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(["fg555", "bg555", "calls", *MODES, "one_example", "candidate_fg555",
                         *("candidate_"+x for x in MODES)])
        for (fg, bg), n in r["risk"].most_common():
            alt = candidate(fg, bg)
            actual, trial = ratios(fg, bg), ratios(alt, bg)
            a, b, c = map(color_label, (fg, bg, alt))
            example = r["examples"][fg, bg]
            writer.writerow([a, b, n, *(round(z, 4) for z in actual), example, c,
                             *(round(z, 4) for z in trial)])
            if min(actual) < 3:
                table.append(f"| {a} | {b} | {n} | {actual[0]:.2f} | {min(actual):.2f} | "
                             f"{c} | {min(trial):.2f} | {example} |")
            for mode, after in zip(MODES, trial):
                estimate[mode] += n if after < 3 else 0
    r["candidate_below3"] = estimate
    return "\n".join(table)


def verify_coverage(out, r, atlas):
    expected = dict(box=118, tick=118, dash=216, selected=192, unselected=192,
                    underline=288, notch=64)
    expected.update({"heart-full": 288, "heart-empty": 288, "no-line": 288, "no-notch": 64})
    for key, n in expected.items():
        if r["checks"][key] != Counter(dict.fromkeys(MODES, n)):
            r["errors"].append(f"状态覆盖数不符 {key}")
    for key, n in dict(mail=48, hide=48, deck=36, last=1, detail=4, height=4, stamp=24,
                       badge=18, restore=18).items():
        if r["checks"][key]["text"] != n:
            r["errors"].append(f"提示覆盖数不符 {key}")
    if r["pages"] != {"Q38": 833, "STORY-04": 1710, "extra": 254}:
        r["errors"].append("页数不符")
    if not all(r["tone"][key] for key in ("light", "dark")):
        r["errors"].append("缺少深色或浅色背景")
    if len(r["fonts"]) != 1 or any(not r["used"][c] for c in SPECIAL):
        r["errors"].append("字形表不一致或未触发标点与四向箭头")
    r["missing"] = [c for c in r["used"] if not sum(atlas[c])]
    if r["missing"]:
        r["errors"].append("空点阵 " + "".join(r["missing"]))
    if len({atlas[c] for c in r["used"]}) != len(r["used"]):
        r["errors"].append("不同字符的字形完全相同")
    with (out/"characters.csv").open("x", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(["glyph", "calls_with_repeat", "ink_pixels", "5x7_bits"])
        for c, n in sorted(r["used"].items()):
            bits = "".join(map(str, atlas[c]))
            writer.writerow([c, n, sum(atlas[c]), "/".join(bits[j:j+5] for j in range(0,35,5))])


def report(out, r):
    rows = palette(out, r)
    # Release gate for actual measured ink. Candidate colour estimates are
    # advisory only and must never substitute for pixels in this run.
    if any(r["below45"].values()):
        r["errors"].append("文字主底色对比度低于 4.5，检查 palette.csv")
    del r["risk"], r["examples"]
    r["fonts"] = sorted(r["fonts"])
    r["unique"] = len(r["unique"])
    r["automated"] = "FAIL" if r["errors"] else "PASS"
    r["human_readability"] = "REVIEW"
    r["total_pages"] = sum(r["pages"].values())
    r["total_calls"] = sum(r["calls"].values())
    r["glyph_kinds"] = len(r["used"])
    r["glyph_occurrences"] = sum(r["used"].values())
    (out/"summary.json").write_text(json.dumps(r, indent=2, ensure_ascii=False)+"\n")
    special = "、".join(f"{c} {r['used'][c]} 次" for c in SPECIAL)
    counts = "\n".join(f"| {m} | {r['below3'][m]} | {r['below45'][m]} | {r['candidate_below3'][m]} |"
                       for m in MODES)
    key = r["longest"]
    story = ("另在 STORY-02 的锁定、解锁和委托选择页用现场状态比对实机像素。对照五种视图核对 70 次形状，同时故意颠倒好感或选择位，要求每种模式都能检出矛盾。详情见 summary.json 的 story。"
             if r["story"] else "本次未导入 STORY-02 游戏状态与配套实机截图。")
    message = f"""# T33、T34　原生字形与色觉复核

**自动断言 {r['automated']}。可读性仍需人工验收。** 这里只检查字形、布局、部分状态标记与指定的实机静帧。已有五种视图的文字主底色检查，低于 4.5 将判为失败。纹理与逐像素邻边需另外运行扩展检查。若有断言错误，请先检查 summary.json 的 errors。

## 样本与复现

- Q38 的 {r['pages']['Q38']} 页、STORY-04 的 {r['pages']['STORY-04']} 页、补充的 {r['pages']['extra']} 页，合计 {r['total_pages']} 个状态。包括相似状态与局部刷新，不代表同样数量的独立界面。
- 在 Linux 工程外指定全新目录，运行 /usr/bin/python3 -B scripts/qa/vision.py OUT --pl110 QEMU1.png QEMU2.png --story STORY-02/play。需有 gcc、Pillow 和完整构建。两个可选参数分别接受无损截图和本次 STORY-02 的 play 目录。都省略时只做宿主分析。
- 同一份游戏绘制源码通过 GAME_PREVIEW 在宿主编译，组合原布局用例、剧情循环与附加状态。输出到临时目录，不改卡带。构建与源码摘要见 summary.json，原用例指标见 renderer.log。这里没有重新执行整套系统测试。
- 另读入 {len(r['pl110'])} 张 640×480 的 PL110 原图。抽取从 (20,36) 起的 600×400 区域，反取 240×160，再按内核交替复制 2、3 个像素，逐点比较，核查 RGB555 低位。标题与 P/M/F5/F9/F10 提示按实际内核字库逐像素比对。图片摘要、差异像素与字形误差见 pl110。只能证明所给帧的显示结果，不能推定其余页面都在 QEMU 逐一验证过，也不能判断闪烁、输入时延或音效。

- {story}

## T34　文字与边界

- {r['total_calls']} 次非空绘字，{r['unique']} 个不同字符串，{r['glyph_occurrences']} 个非空白字符，涉及 {r['glyph_kinds']} 种。逐字调用 5×7 原绘制函数采集点阵，并核对笔画像素数、边界和原布局探针。缺失字形 {len(r['missing'])} 种。
- {special}。频次及每个字形的 7 行点阵见 characters.csv。
- 最长字串之一为「{key['text']}」，{len(key['text'])} 个字符，右界 {key['right']}。所有调用中最右边界是 {r['right'][0]}，以 240 为界，右端不计入。核查的是绘制后的分行字串，未覆盖的分支和分行前的截断仍需另查。
- 末帧有 {len(r['changed'])} 次笔画颜色改变。Q38 临时徽章覆盖鸟名，原字和底色出现同色像素也会保留部分原色。逐次核对 BADGE 与清除后 ROBIN - SPECIAL GUEST 的笔画，详见 markers.csv。此项以像素值判断，无法辨别同色重绘。

## T33　状态可辨识性

- 行为格对照 118 个空框、118 个勾和 216 个短横。委托 192 个已选箭头和 192 个无箭头。好感 288 个空心、288 个实心，逐项核对下划线。对焦有、无金区各 64 帧，移过光标后检查深色三角的 6、4、2 像素宽度。
- 上述几何检查对原色、灰度及三种模拟逐点核对。依据与邻近底色的亮度比是否达到 1.5 分割图案，1.5 仅供检测形状。即使图案存在，人眼也可能难辨。另核对 48 组信件与观察点状态、36 个船员状态、24 个地方章、5 个照片提示和 4 个海上高度提示的实际文本。
- samples 内每张对照图按原色、灰度、红色觉、绿色觉、蓝色觉模拟排列，各列为 240×160 原尺寸、300×200 双线性缩放、600×400 内核复制方式。请按 100% 显示比查看，重点对照 choice、heart、behavior、gold 与 nogold。单张原尺寸图以 -240 结尾。这里只导出代表页，场景号见 summary.json 的 samples。
- 颜色按内核 RGB555 展开到 8 位，计算线性 sRGB。灰度使用亮度，色觉模拟使用 [Machado 模拟矩阵](https://github.com/colour-science/colour/blob/develop/colour/blindness/datasets/machado2010.py) 强度 1.0，裁剪到显示色域，再量化为 8 位。模拟不代表任何特定玩家的真实视觉。

## 低对比文字与候选实验

按每次绘字前笔画下最常见的底色，计算前景与底色的相对亮度比。浅底 {r['tone']['light']} 次、深底 {r['tone']['dark']} 次。完全被改色的文字不计入。3 和 4.5 用作筛查线，不能代替小字阅读测试。纹理背景其他像素、部分覆盖、同色重绘与双线性模糊仍会影响观感。

|模式|实测低于 3|实测低于 4.5|仅估算候选低于 3|
|---|---:|---:|---:|
{counts}

以下列出至少一种视图低于 3 的组合。每行数字是该前景与底色在全部绘字中的出现次数。RGB 分量范围为 0 到 31。候选仅在原背景上代入另一种前景色做计算，尚未修改、编译、回归或实机试玩，不能把估算值当作成品结果。完整低于 4.5 的组合与五组比值见 palette.csv，逐次调用可按 suite 和 page 关联 strings.csv.gz 与 pages.csv。

|现字色|底色|出现次数|原色比|五视图最低|候选字色|候选最低|一处实际样本|
|---|---|---:|---:|---:|---|---:|---|
{rows}

本版要求每个已测字串在五种视图下与笔画主底色的亮度比均达到 4.5。候选值只供诊断。委托箭头和生境、相册首次记录与不可达行为、船员状态、存读档选中态分别使用深浅底对应的文字色。

保留锁定文字、空心框、勾、下划线与三角。另用完整渲染帧复核笔画下面积较小的异色背景。屏幕实际亮度、视距与不同玩家的阅读体验需要人工复核。
"""
    (out/"review.md").write_text(message, encoding="utf-8")



def hashes(root):
    files = [root / name for name in (
        "src/kernel/main.c", "src/kernel/drivers.c", "build/kernel.elf", "build/feather.gba",
        "build/font.h", "build/game_assets/backgrounds.h", "scripts/qa/layout.c",
        "scripts/qa/layout.py", "scripts/qa/story_layout.py")]
    files.extend(sorted((root/"src/game").glob("*.[hc]")))
    values = {str(path.relative_to(root)): sha(path) for path in files}
    for name in ("vision.py", "vision_probe.h", "nanhui_book.c"):
        values["scripts/qa/"+name] = sha(HERE / name)
    return values


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path, help="工程之外的新目录")
    parser.add_argument("--project", type=Path, default=HERE.parents[1], help="已完整构建的工程")
    parser.add_argument("--pl110", nargs="+", type=Path, default=[], help="无损原图，可传多张")
    parser.add_argument("--story", type=Path, help="同版本 STORY-02 的 play 目录，含实机帧和状态")
    parser.add_argument("--nanhui-book", nargs=2, type=Path, metavar=("SOUND", "PLAN"),
                        help="南汇声迹开启和湿地双拍计划两张实机原图，分别与完整参考帧逐像素核对")
    args = parser.parse_args()
    root, out = args.project.resolve(), args.out.resolve()
    if out.is_relative_to(root) or out.is_relative_to(HERE.parents[1]):
        parser.error("请使用工程外新目录")
    results = dict(errors=[], fonts=set(), used=Counter(), unique=set(), right=(0, ""),
                   longest=dict(text=""), overwritten=Counter(), changed=[], tone=Counter(),
                   below3=Counter(), below45=Counter(), risk=Counter(), examples={},
                   checks=defaultdict(Counter), pages={}, samples={}, pl110={}, story={}, calls=Counter(),
                   hashes=hashes(root))
    out.mkdir(parents=True, exist_ok=False)
    samples = out / "samples"
    samples.mkdir()
    with (out/"renderer.log").open("x") as log, \
            (out/"pages.csv").open("x", newline="") as f, \
            (out/"markers.csv").open("x", newline="") as g, \
            gzip.open(out/"strings.csv.gz", "xt", encoding="utf-8-sig", newline="") as h:
        pages, checks, strings = map(csv.writer, (f, g, h))
        pages.writerow(["suite", "page", "label", "choice", "friends", "possible", "behavior",
                        "region", "mail", "lookout", "phase", "rgb555_frame_sha256"])
        checks.writerow(["suite", "page", "label", "expected", "mode", "match", "min_ratio"])
        strings.writerow(["suite", "page", "x", "y", "scale", "text", "hex", "right", "ink",
                          "clipped", "changed", "fg555", "bg555", "dominant_pixels", *MODES])
        for suite in ("Q38", "STORY-04", "extra"):
            with tempfile.TemporaryDirectory(dir=out) as td:
                t = Path(td)
                if not compile_suite(root, t, suite, root/"build/game_assets", log):
                    results["errors"].append(f"布局探针异常 {suite}，详见 renderer.log")
                atlas, visible = inspect_text(t, suite, strings, results)
                scan_frames(t, suite, atlas, visible, results, pages, checks, samples)
                print(suite, results["pages"][suite], "pages", results["calls"][suite],
                      "text calls", flush=True)
    verify_coverage(out, results, atlas)
    for n, path in enumerate(args.pl110, 1):
        verify_screen(root, path, n, samples, results)
    if args.nanhui_book:
        for path, ref in zip(args.nanhui_book, nanhui_pages(root), strict=True):
            verify_screen(root, path, len(results["pl110"])+1, samples, results, reference=ref)
    if args.story:
        story_frames(root, args.story, samples, results, atlas)
    if hashes(root) != results["hashes"]:
        results["errors"].append("运行中源码、构建或脚本发生变化")
    report(out, results)
    print(results["automated"], "T33/T34 automated", results["total_pages"], "states,",
          results["glyph_kinds"], "glyphs,", len(results["pl110"]), "PL110 samples,",
          len(results["errors"]), "errors. Human readability: REVIEW.")
    return int(bool(results["errors"]))


if __name__ == "__main__":
    sys.exit(main())



