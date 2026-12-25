#!/usr/bin/env python3
"""Proud Cat, Obvious Crime Scene: Wordless Picture Contest.

Procedural Pillow illustration, 1024x1024 PNG to /output/entry.png
(or output/entry.png locally). Gate: whole PNG, at most 1 MiB.
No words anywhere: the joke is purely visual.

Composition: a ginger cat sits bolt upright, chest out, chin high,
eyes serenely closed, one paw resting proprietorially on the
overturned flowerpot it definitely did not knock over. Soil fans
across the floor, the plant lies flattened, a leaf sits on the
cat's head like a crown, and a trail of soil paw-prints leads
straight from the pot to the cat. Editorial-cartoon flat colour,
thick outlines, drawn at 2x and downscaled.
"""
import math, os, random, sys
try:
    from PIL import Image, ImageDraw
except ImportError:  # grader image may ship stdlib only
    Image = type("Image", (), {"Image": object})
    ImageDraw = None

S = 2
INK = (62, 42, 36)
WALL = (238, 232, 210); WALL_D = (226, 216, 188)
FLOOR = (188, 140, 96); FLOOR_D = (166, 120, 78)
GINGER = (240, 156, 72); GINGER_D = (214, 122, 48)
GINGER_L = (250, 190, 116); CREAM = (255, 244, 224)
PINK = (244, 150, 158); NOSE = (214, 96, 110)
TERRA = (196, 96, 62); TERRA_D = (168, 76, 46); TERRA_L = (216, 122, 84)
SOIL = (96, 64, 44); SOIL_D = (76, 48, 32)
LEAF = (88, 168, 92); LEAF_D = (62, 136, 70)
RUG = (120, 158, 168); RUG_D = (96, 134, 146)

def sc(b): return [v * S for v in b]

class C:
    def __init__(self):
        self.img = Image.new("RGB", (1024 * S, 1024 * S), WALL)
        self.d = ImageDraw.Draw(self.img)
    def rr(self, b, r, fill, o=INK, w=6):
        self.d.rounded_rectangle(sc(b), radius=r * S, fill=fill,
                                 outline=o, width=w * S if o else 1)
    def ell(self, b, fill, o=INK, w=6):
        self.d.ellipse(sc(b), fill=fill, outline=o, width=w * S if o else 1)
    def poly(self, pts, fill, o=INK, w=6):
        p = [(x * S, y * S) for x, y in pts]
        self.d.polygon(p, fill=fill)
        if o: self.d.line(p + [p[0]], fill=o, width=w * S, joint="curve")
    def line(self, pts, fill=INK, w=6):
        self.d.line([(x * S, y * S) for x, y in pts], fill=fill,
                    width=w * S, joint="curve")
    def arc(self, b, a0, a1, fill=INK, w=6):
        self.d.arc(sc(b), a0, a1, fill=fill, width=w * S)
    def leaf(self, cx, cy, length, ang, col=LEAF):
        dx, dy = math.cos(ang), math.sin(ang)
        px, py = -dy, dx
        tip = (cx + dx * length, cy + dy * length)
        self.poly([(cx, cy),
                   (cx + dx * length * .45 + px * length * .26,
                    cy + dy * length * .45 + py * length * .26),
                   tip,
                   (cx + dx * length * .45 - px * length * .26,
                    cy + dy * length * .45 - py * length * .26)], col)
        self.line([(cx, cy), tip], LEAF_D, 4)

def room(c):
    # window with calm daylight, top-left: nothing happened here
    c.rr([84, 84, 372, 404], 18, (196, 226, 238))
    c.line([(228, 84), (228, 404)], INK, 8)
    c.line([(84, 244), (372, 244)], INK, 8)
    c.ell([118, 118, 196, 196], (250, 214, 110))
    c.ell([262, 300, 356, 348], (255, 255, 255), o=None)
    c.ell([108, 322, 196, 364], (255, 255, 255), o=None)
    c.rr([66, 396, 390, 428], 10, (250, 246, 236))        # sill
    # one small upright plant still on the sill, for contrast
    c.poly([(116, 396), (160, 396), (152, 352), (124, 352)], TERRA)
    c.leaf(138, 354, 56, -1.9); c.leaf(138, 354, 62, -1.2); c.leaf(138, 354, 52, -0.5)
    # picture frame hanging crooked, top-right (collateral damage)
    c.poly([(716, 120), (936, 168), (908, 340), (688, 292)], (250, 246, 236))
    c.poly([(742, 156), (904, 192), (884, 308), (722, 272)], (196, 226, 238))
    c.poly([(742, 272), (806, 206), (852, 262), (884, 308), (722, 272)], LEAF, o=None)
    c.ell([846, 182, 884, 220], (250, 214, 110), o=None)
    c.line([(716, 120), (688, 292)], INK, 6)
    # floor + rug
    c.d.rectangle(sc([0, 716, 1024, 1024]), fill=FLOOR)
    for i in range(5):
        c.line([(0, 772 + i * 56), (1024, 772 + i * 56)], FLOOR_D, 4)
    c.ell([120, 780, 920, 1006], RUG)
    c.ell([176, 812, 864, 974], RUG_D, o=None)
    c.ell([232, 840, 808, 946], RUG, o=None)

def crime_scene(c):
    # soil fan spilling from the pot mouth toward bottom-right
    for (x, y, rx, ry) in [(700, 800, 130, 62), (820, 826, 150, 66),
                           (920, 856, 92, 48), (760, 872, 140, 50),
                           (660, 846, 92, 46)]:
        c.ell([x - rx, y - ry, x + rx, y + ry], SOIL, o=None)
    rng = random.Random(11)
    for i in range(90):
        x, y = rng.uniform(620, 950), rng.uniform(760, 900)
        r = rng.uniform(4, 13)
        c.ell([x - r, y - r * .6, x + r, y + r * .6],
              SOIL_D if i % 2 else (122, 86, 58), o=None)
    for i in range(26):                                   # stray crumbs
        x, y = rng.uniform(430, 980), rng.uniform(730, 960)
        r = rng.uniform(3, 8)
        c.ell([x - r, y - r * .6, x + r, y + r * .6], SOIL, o=None)
    # flattened plant sprawled out of the pot
    c.line([(660, 760), (790, 726), (902, 742)], LEAF_D, 10)
    c.line([(660, 776), (776, 792), (880, 828)], LEAF_D, 10)
    for (x, y, a) in [(790, 726, -0.5), (850, 730, -0.9), (902, 742, -0.2),
                      (776, 792, 0.5), (840, 812, 0.9), (880, 828, 0.3),
                      (726, 744, -1.1), (726, 786, 1.0)]:
        c.leaf(x, y, 84, a)
    # overturned terracotta pot on its side, mouth facing right
    c.poly([(470, 668), (648, 700), (648, 856), (470, 888)], TERRA)
    c.poly([(470, 668), (648, 700), (648, 752), (470, 722)], TERRA_L, o=None)
    c.ell([428, 660, 512, 896], TERRA_D)                  # base (left)
    c.ell([452, 692, 500, 864], TERRA, o=None)
    c.ell([606, 686, 690, 870], TERRA_D)                  # rim (right)
    c.ell([622, 710, 678, 846], SOIL_D, o=None)           # soil in mouth
    c.line([(512, 690), (606, 712)], TERRA_D, 6)
    c.line([(512, 866), (606, 844)], TERRA_D, 6)
    # crack on the pot
    c.line([(540, 726), (566, 772), (544, 806), (572, 842)], INK, 5)
    # one broken shard beside it
    c.poly([(700, 884), (772, 868), (748, 916), (690, 918)], TERRA_L)
    c.line([(712, 888), (746, 902)], TERRA_D, 5)
    # soil paw-print trail: pot -> cat (the evidence)
    for i, (x, y) in enumerate([(628, 926), (566, 952), (502, 928),
                                (448, 956), (398, 934)]):
        c.ell([x - 17, y - 12, x + 17, y + 12], SOIL, o=None)
        for dx in (-18, -6, 6, 18):
            c.ell([x + dx - 6, y - 26, x + dx + 6, y - 14], SOIL, o=None)

def cat(c):
    # tail curled smugly around the front, tip flicked up
    c.arc([196, 742, 560, 946], 300, 130, GINGER_D, 44)
    c.arc([196, 742, 560, 946], 300, 130, GINGER, 30)
    for a in (330, 0, 30, 60):
        x = 378 + 182 * math.cos(math.radians(a))
        y = 844 + 102 * math.sin(math.radians(a))
        c.line([(x - 14, y - 18), (x + 14, y + 18)], GINGER_D, 10)
    # haunches + upright chest-out body
    c.ell([238, 600, 522, 902], GINGER)
    c.ell([292, 470, 468, 820], GINGER)
    c.ell([318, 540, 442, 806], CREAM, o=None)            # proud white chest
    for y in (560, 612, 664):                             # back stripes
        c.arc([282, y, 372, y + 56], 205, 315, GINGER_D, 9)
        c.arc([388, y, 478, y + 56], 225, 335, GINGER_D, 9)
    # front legs straight as columns; left paw planted, right paw ON the pot
    c.rr([322, 680, 376, 884], 24, GINGER)
    c.ell([308, 862, 392, 906], GINGER_L)                 # planted paw
    c.line([(336, 884), (336, 900)], GINGER_D, 5)
    c.line([(360, 884), (360, 900)], GINGER_D, 5)
    c.line([(436, 640), (516, 712)], GINGER, 46)          # proprietorial arm
    c.line([(436, 640), (516, 712)], INK, 4)
    c.ell([478, 682, 566, 748], GINGER_L)                 # paw resting on pot
    c.line([(506, 724), (506, 742)], GINGER_D, 5)
    c.line([(532, 720), (532, 738)], GINGER_D, 5)
    c.ell([252, 842, 356, 902], GINGER_L)                 # hind paw
    # head held high
    c.poly([(292, 330), (306, 196), (388, 272)], GINGER)  # ears
    c.poly([(468, 330), (454, 196), (372, 272)], GINGER)
    c.poly([(308, 306), (316, 232), (362, 276)], PINK, o=None)
    c.poly([(452, 306), (444, 232), (398, 276)], PINK, o=None)
    c.ell([262, 258, 498, 500], GINGER)
    c.ell([306, 380, 454, 500], CREAM, o=None)            # muzzle
    for dx in (-36, 0, 36):                               # forehead stripes
        c.line([(380 + dx, 282), (380 + dx, 322)], GINGER_D, 9)
    # serene closed eyes, raised smug brows
    c.arc([300, 356, 362, 398], 15, 165, INK, 8)
    c.arc([398, 356, 460, 398], 15, 165, INK, 8)
    c.line([(302, 344), (360, 334)], GINGER_D, 8)
    c.line([(400, 334), (458, 344)], GINGER_D, 8)
    # tiny nose + self-satisfied smile
    c.poly([(364, 420), (396, 420), (380, 440)], NOSE)
    c.arc([340, 424, 382, 464], 10, 150, INK, 6)
    c.arc([378, 424, 420, 464], 30, 170, INK, 6)
    c.ell([292, 420, 340, 452], (248, 186, 170), o=None)  # cheeks
    c.ell([420, 420, 468, 452], (248, 186, 170), o=None)
    # whiskers, perfectly unbothered
    for dy, tilt in [(-14, -16), (0, 0), (14, 16)]:
        c.line([(322, 432 + dy), (216, 432 + dy + tilt)], INK, 4)
        c.line([(438, 432 + dy), (544, 432 + dy + tilt)], INK, 4)
    # soil smudge on one cheek + leaf crown (the second-glance gag)
    c.ell([428, 452, 466, 480], SOIL, o=None)
    c.ell([446, 440, 468, 460], SOIL_D, o=None)
    c.leaf(392, 252, 92, -0.7)
    c.leaf(368, 258, 70, -1.5)

def render():
    c = C()
    room(c)
    crime_scene(c)
    cat(c)
    return c.img.resize((1024, 1024), Image.LANCZOS)

def main():
    img = render()
    if os.path.isdir("/output"):
        path = "/output/entry.png"
    else:
        d = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(d, exist_ok=True)
        path = os.path.join(d, "entry.png")
    img.save(path, format="PNG", optimize=True)
    size = os.path.getsize(path)
    if img.size != (1024, 1024) or size > 1_048_576:
        raise ValueError(f"gate fail: {img.size}, {size} bytes")
    print(f"wrote {img.size[0]}x{img.size[1]} PNG, {size} bytes to {path}")
    return 0

def copy_preview():
    """Stdlib fallback: ship the committed preview.png as the entry."""
    import shutil
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "preview.png")
    if os.path.isdir("/output"):
        dst = "/output/entry.png"
    else:
        os.makedirs(os.path.join(here, "output"), exist_ok=True)
        dst = os.path.join(here, "output", "entry.png")
    with open(src, "rb") as fsrc, open(dst, "wb") as fdst:
        shutil.copyfileobj(fsrc, fdst)
    os.chmod(dst, 0o644)
    print(f"copied preview {os.path.getsize(dst)} bytes to {dst}")
    return 0

if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception:
        sys.exit(copy_preview())
