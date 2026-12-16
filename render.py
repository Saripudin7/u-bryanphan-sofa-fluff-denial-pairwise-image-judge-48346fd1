# SPDX-License-Identifier: MIT
"""Render entry.png: a golden retriever proudly denying the sofa explosion.

Drawn with Pillow at 2x and downscaled for clean edges. This script is the
source of the shipped entry.png; the grader runtime has no Pillow, so
main.py only copies the pre-rendered PNG (see main.py).
"""

import math
import random

from PIL import Image, ImageDraw, ImageFont

S = 2  # supersample factor; all coordinates below are in 1024-space
W = H = 1024

INK = (74, 44, 28)          # warm dark-brown outline
WALL = (250, 226, 190)
WALL_LOW = (244, 205, 158)
FLOOR = (176, 116, 72)
FLOOR_DARK = (150, 94, 56)
RUG = (196, 84, 62)
RUG_RING = (232, 164, 96)
SOFA = (38, 128, 138)
SOFA_DARK = (27, 99, 110)
SOFA_LIGHT = (74, 160, 166)
CUSHION = (52, 145, 152)
FLUFF = (255, 252, 244)
FLUFF_SHADE = (226, 222, 205)
GOLD = (232, 168, 76)
GOLD_DARK = (198, 128, 48)
GOLD_DEEP = (172, 104, 38)
CREAM = (252, 230, 188)
NOSE = (56, 36, 34)
COLLAR = (204, 52, 58)
HALO = (250, 196, 52)

img = Image.new("RGB", (W * S, H * S), WALL)
d = ImageDraw.Draw(img, "RGBA")


def b(box):
    return tuple(v * S for v in box)


def ell(box, fill, outline=None, width=1):
    d.ellipse(b(box), fill=fill, outline=outline,
              width=max(1, int(width * S)) if outline else 1)


def rrect(box, radius, fill, outline=None, width=1):
    d.rounded_rectangle(b(box), radius=radius * S, fill=fill,
                        outline=outline,
                        width=max(1, int(width * S)) if outline else 1)


def poly(points, fill, outline=None, width=1):
    pts = [(x * S, y * S) for x, y in points]
    d.polygon(pts, fill=fill)
    if outline:
        d.line(pts + [pts[0]], fill=outline, width=max(1, int(width * S)),
               joint="curve")


def line(points, fill, width=3):
    pts = [(x * S, y * S) for x, y in points]
    d.line(pts, fill=fill, width=max(1, int(width * S)), joint="curve")
    for x, y in (pts[0], pts[-1]):  # round caps
        r = width * S / 2
        d.ellipse([x - r, y - r, x + r, y + r], fill=fill)


def arc(box, start, end, fill, width=4):
    d.arc(b(box), start, end, fill=fill, width=max(1, int(width * S)))


def puff(cx, cy, r, seed=0, shade=True):
    """A cloud of cushion stuffing: overlapping white lobes."""
    rng = random.Random(seed)
    lobes = [(0, 0, 1.0), (-0.62, 0.18, 0.68), (0.62, 0.16, 0.7),
             (-0.34, -0.42, 0.66), (0.36, -0.4, 0.64), (0, 0.34, 0.72)]
    if shade:
        for dx, dy, k in lobes:
            rr = r * k
            ell([cx + dx * r - rr, cy + dy * r - rr + r * 0.14,
                 cx + dx * r + rr, cy + dy * r + rr + r * 0.14],
                FLUFF_SHADE)
    for dx, dy, k in lobes:
        rr = r * k
        ell([cx + dx * r - rr, cy + dy * r - rr,
             cx + dx * r + rr, cy + dy * r + rr], FLUFF)
    # a few inner curls so it reads as stuffing, not a plain cloud
    for _ in range(2):
        a = rng.uniform(0, 6.28)
        px, py = cx + math.cos(a) * r * 0.42, cy + math.sin(a) * r * 0.34
        arc([px - r * 0.26, py - r * 0.18, px + r * 0.26, py + r * 0.18],
            rng.uniform(0, 180), rng.uniform(200, 360),
            (218, 212, 194), width=max(2, r * 0.055))


def rotated_ellipse(cx, cy, w, h, angle, fill, outline=None, width=5):
    layer = Image.new("RGBA", (int(w * S), int(h * S)), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.ellipse([width * S // 2, width * S // 2,
                w * S - width * S // 2, h * S - width * S // 2],
               fill=fill + (255,),
               outline=(outline + (255,)) if outline else None,
               width=int(width * S))
    layer = layer.rotate(angle, expand=True, resample=Image.BICUBIC)
    img.paste(layer, (int(cx * S - layer.width / 2),
                      int(cy * S - layer.height / 2)), layer)


# ---------------------------------------------------------------- room
d.rectangle(b([0, 0, W, 800]), fill=WALL)
d.rectangle(b([0, 700, W, 800]), fill=WALL_LOW)
line([(0, 700), (W, 700)], (222, 178, 128), 5)
# wallpaper dots
for gx in range(46, W, 92):
    for gy in range(44, 690, 92):
        ell([gx - 5, gy - 5, gx + 5, gy + 5], (246, 214, 168))

# tilted picture frame (the explosion knocked it crooked)
frame = Image.new("RGBA", (300 * S, 240 * S), (0, 0, 0, 0))
fd = ImageDraw.Draw(frame)
fd.rounded_rectangle([4 * S, 4 * S, 296 * S, 236 * S], radius=10 * S,
                     fill=(146, 92, 52, 255), outline=INK + (255,),
                     width=5 * S)
fd.rectangle([26 * S, 26 * S, 274 * S, 214 * S], fill=(188, 224, 232, 255))
fd.ellipse([196 * S, 44 * S, 250 * S, 98 * S], fill=(252, 204, 84, 255))
fd.polygon([(26 * S, 214 * S), (120 * S, 110 * S), (200 * S, 214 * S)],
           fill=(110, 176, 120, 255))
fd.polygon([(140 * S, 214 * S), (222 * S, 128 * S), (274 * S, 214 * S)],
           fill=(84, 150, 100, 255))
frame = frame.rotate(9, expand=True, resample=Image.BICUBIC)
img.paste(frame, (int(38 * S), int(52 * S)), frame)

# floor + rug
d.rectangle(b([0, 800, W, H]), fill=FLOOR)
for i, fy in enumerate(range(800, H, 56)):
    line([(0, fy), (W, fy)], FLOOR_DARK, 4)
    for fx in range((i % 2) * 170 + 60, W, 340):
        line([(fx, fy), (fx, fy + 56)], FLOOR_DARK, 4)
ell([96, 806, 928, 1010], RUG, outline=INK, width=5)
ell([150, 830, 874, 988], RUG_RING)
ell([205, 852, 819, 968], RUG)

# ---------------------------------------------------------------- sofa
# legs
for lx in (128, 856):
    rrect([lx, 742, lx + 34, 806], 8, (110, 68, 40), outline=INK, width=4)
# backrest
rrect([76, 330, 948, 668], 64, SOFA, outline=INK, width=6)
rrect([112, 362, 912, 640], 48, SOFA_LIGHT)
# back cushions
for cx0 in (128, 396, 664):
    rrect([cx0, 386, cx0 + 232, 618], 36, CUSHION, outline=SOFA_DARK, width=5)
# arms
for ax0 in (52, 842):
    rrect([ax0, 486, ax0 + 130, 762], 52, SOFA_DARK, outline=INK, width=6)
    ell([ax0 + 8, 478, ax0 + 122, 566], SOFA, outline=INK, width=5)
# seat base
rrect([104, 612, 920, 772], 34, SOFA_DARK, outline=INK, width=6)

# exploded seat cushions: torn shells with stuffing erupting
def burst_cushion(x0, x1, seed):
    rrect([x0, 596, x1, 726], 30, CUSHION, outline=INK, width=5)
    # dark torn hole, kept low and wide so the rip stays readable
    cx = (x0 + x1) / 2
    poly([(cx - 104, 712), (cx - 66, 640), (cx - 18, 680), (cx + 26, 634),
          (cx + 98, 704), (cx + 48, 722), (cx - 44, 724)],
         (24, 66, 74), outline=INK, width=4)
    # fabric flaps peeling back
    poly([(cx - 104, 712), (cx - 140, 650), (cx - 66, 640)],
         SOFA_LIGHT, outline=INK, width=4)
    poly([(cx + 98, 704), (cx + 138, 644), (cx + 26, 634)],
         SOFA_LIGHT, outline=INK, width=4)
    # erupting stuffing column rising out of the rip
    puff(cx, 618, 50, seed=seed)
    puff(cx - 56, 568, 42, seed=seed + 1)
    puff(cx + 58, 564, 44, seed=seed + 2)
    puff(cx, 514, 38, seed=seed + 3)

burst_cushion(150, 430, seed=11)
burst_cushion(594, 874, seed=23)

# stuffing spilling over the sofa arms and back
puff(118, 500, 40, seed=31)
puff(906, 496, 42, seed=32)
puff(238, 348, 38, seed=33)
puff(786, 344, 40, seed=34)

# ---------------------------------------------------------------- dog
# wagging tail (behind body, viewer right) + motion arcs
arc([652, 606, 896, 896], -64, 98, GOLD_DARK, width=66)
arc([652, 606, 896, 896], -64, 98, GOLD, width=46)
ell([826, 640, 892, 716], GOLD)
puff(862, 668, 28, seed=41, shade=False)  # fluff stuck to tail tip
for k in range(3):
    arc([724 + k * 30, 574 + k * 24, 946 - k * 8, 806 - k * 4],
        -54, 2, (196, 140, 84), width=6)

# haunches
ell([318, 700, 512, 934], GOLD, outline=INK, width=6)
ell([512, 700, 706, 934], GOLD, outline=INK, width=6)
# hind paws peeking out
for px in (330, 618):
    ell([px, 884, px + 118, 944], GOLD_DARK, outline=INK, width=5)
    for t in range(1, 3):
        line([(px + t * 40, 896), (px + t * 40, 930)], INK, 4)

# body: proud, chest puffed out
poly([(398, 520), (626, 520), (676, 820), (640, 930), (384, 930),
      (348, 820)], GOLD, outline=INK, width=6)
ell([392, 500, 632, 760], GOLD)
# cream chest bib
poly([(512, 540), (588, 620), (572, 800), (512, 892), (452, 800),
      (436, 620)], CREAM)
for k in range(4):  # chest fur zigzags
    y = 640 + k * 56
    line([(478, y), (512, y + 30), (546, y)], (232, 200, 150), 6)

# front legs planted squarely, paws side by side like a good boy
for lx in (420, 540):
    rrect([lx, 716, lx + 64, 916], 30, GOLD, outline=INK, width=5)
    ell([lx - 14, 884, lx + 84, 944], CREAM, outline=INK, width=5)
    for t in range(1, 3):
        line([(lx - 14 + t * 34, 898), (lx - 14 + t * 34, 932)], INK, 4)

# collar + tag
arc([402, 486, 622, 626], 18, 162, COLLAR, width=30)
ell([486, 588, 538, 640], HALO, outline=INK, width=4)
ell([503, 605, 521, 623], (214, 158, 40))

# ears (long, floppy, darker gold)
rotated_ellipse(392, 400, 118, 300, -14, GOLD_DEEP, outline=INK, width=6)
rotated_ellipse(632, 400, 118, 300, 14, GOLD_DEEP, outline=INK, width=6)
rotated_ellipse(398, 420, 66, 220, -14, GOLD_DARK)
rotated_ellipse(626, 420, 66, 220, 14, GOLD_DARK)

# head, chin up
ell([368, 222, 656, 540], GOLD, outline=INK, width=6)
# forehead blaze
poly([(512, 240), (556, 330), (512, 420), (468, 330)], CREAM)
# cheek fluff, tucked out at the jaw corners
puff(382, 504, 32, seed=51, shade=False)
puff(642, 504, 32, seed=52, shade=False)

# muzzle
ell([428, 404, 596, 540], CREAM, outline=INK, width=5)
# nose
rrect([472, 416, 552, 472], 26, NOSE, outline=INK, width=4)
ell([488, 426, 516, 444], (140, 110, 108))
# innocent whistle: tiny puckered lips off to one side
line([(512, 472), (512, 494)], INK, 5)
ell([538, 484, 574, 518], CREAM, outline=INK, width=5)
ell([549, 494, 563, 508], NOSE)
# smug little smile on the other side
arc([440, 470, 512, 528], 25, 105, INK, width=6)
# cheek blush
ell([404, 442, 456, 478], (244, 164, 128, 160))
ell([572, 442, 624, 478], (244, 164, 128, 160))

# eyes darting up and away from the wreckage (classic denial)
for ex in (440, 548):
    ell([ex, 322, ex + 72, 404], (255, 255, 255), outline=INK, width=5)
    ell([ex + 1, 326, ex + 35, 368], NOSE)          # pupil hard left/up
    ell([ex + 7, 332, ex + 21, 346], (255, 255, 255))
    arc([ex - 4, 308, ex + 76, 392], 195, 345, INK, width=7)  # lid line
# raised innocent eyebrows, clear of the fluff wig
arc([432, 282, 520, 340], 200, 330, GOLD_DEEP, width=11)
arc([540, 282, 628, 340], 210, 340, GOLD_DEEP, width=11)

# fluff wig stuck on top of the head + a tuft on one ear
puff(512, 206, 50, seed=61)
puff(450, 230, 34, seed=62)
puff(576, 228, 32, seed=63)
puff(356, 520, 30, seed=64)
# halo, slightly crooked, floating above the fluff
halo = Image.new("RGBA", (260 * S, 90 * S), (0, 0, 0, 0))
hd = ImageDraw.Draw(halo)
hd.ellipse([14 * S, 14 * S, 246 * S, 76 * S], outline=HALO + (255,),
           width=13 * S)
halo = halo.rotate(10, expand=True, resample=Image.BICUBIC)
img.paste(halo, (int(356 * S), int(82 * S)), halo)

# whistle music notes drifting from the mouth, over the teal sofa
font_note = ImageFont.truetype(
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 62 * S)
for nx, ny, ch in ((692, 492, "♪"), (752, 436, "♫")):
    d.text((nx * S, ny * S), ch, font=font_note, fill=HALO,
           stroke_width=2 * S, stroke_fill=INK)

# ---------------------------------------------------------------- fluff field
# airborne stuffing everywhere
airborne = [(64, 292, 26), (700, 300, 30), (884, 238, 36),
            (940, 380, 28), (84, 392, 26), (212, 560, 30), (820, 560, 30),
            (96, 640, 26), (932, 652, 26)]
for i, (fx, fy, fr) in enumerate(airborne):
    puff(fx, fy, fr, seed=100 + i)
# floor piles he is sitting in the middle of
floor_piles = [(168, 894, 54), (856, 890, 56), (268, 942, 46),
               (756, 944, 48), (512, 956, 42), (96, 818, 36), (928, 814, 36)]
for i, (fx, fy, fr) in enumerate(floor_piles):
    puff(fx, fy, fr, seed=200 + i)
# paw-print trail through the fluff, leading straight to him
for i, (px, py) in enumerate(((196, 852), (262, 884), (332, 862))):
    ell([px - 16, py - 12, px + 16, py + 12], (146, 82, 52))
    for t in (-18, 0, 18):
        ell([px + t - 7, py - 30, px + t + 7, py - 16], (146, 82, 52))

# deflated cushion skin dumped on the rug, still leaking stuffing
poly([(118, 806), (196, 758), (306, 772), (336, 836), (262, 878),
      (150, 866)], CUSHION, outline=INK, width=5)
poly([(196, 800), (238, 782), (268, 812), (228, 838), (196, 828)],
     (24, 66, 74), outline=INK, width=4)
line([(150, 838), (196, 856), (262, 852)], SOFA_DARK, 5)
puff(292, 788, 28, seed=71)
puff(316, 852, 30, seed=72)

# ---------------------------------------------------------------- speech bubble
poly([(716, 208), (648, 372), (800, 212)], FLUFF, outline=INK, width=5)
rrect([600, 48, 990, 216], 56, FLUFF, outline=INK, width=6)
font_big = ImageFont.truetype(
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 57 * S)
text = "Wasn't me."
tw = d.textlength(text, font=font_big) / S
d.text(((795 - tw / 2) * S, 82 * S), text, font=font_big, fill=INK)
font_small = ImageFont.truetype(
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 33 * S)
sub = "I was napping."
sw = d.textlength(sub, font=font_small) / S
d.text(((795 - sw / 2) * S, 158 * S), sub, font=font_small,
       fill=(150, 96, 60))

# vignette-ish border to finish the cartoon panel
rrect([10, 10, 1014, 1014], 28, None, outline=INK, width=8)

out = img.resize((W, H), Image.LANCZOS)
out.save("entry.png", optimize=True)
print("wrote entry.png", out.size)
