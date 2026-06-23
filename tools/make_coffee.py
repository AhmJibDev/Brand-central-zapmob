"""
Génère assets/illustrations/zappy_coffee.png — Zappy avec sa tasse
de café fumante (content quotidien / morning post).

Fond transparent. Mascotte 100% fidèle au spritesheet canonique.
"""

import pathlib
import sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from _zappy import draw_zappy, P, L, D, Y  # noqa: E402

from PIL import Image, ImageDraw  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent / "assets" / "illustrations"
SCALE = 10
W_LOGICAL, H_LOGICAL = 72, 60
W, H = W_LOGICAL * SCALE, H_LOGICAL * SCALE

# Palette additionnelle (tasse / café / vapeur)
WHT = (255, 255, 255, 255)
WS  = (224, 220, 224, 255)
CR  = (152,  98,  62, 255)   # café surface (médium)
CRD = ( 96,  56,  30, 255)   # café surface (foncé)
SM  = (240, 240, 245, 255)
SM2 = (210, 210, 220, 255)

img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
draw = ImageDraw.Draw(img)


def px(x, y, color):
    if 0 <= x < W_LOGICAL and 0 <= y < H_LOGICAL and color is not None:
        draw.rectangle(
            [x * SCALE, y * SCALE, (x + 1) * SCALE - 1, (y + 1) * SCALE - 1],
            fill=color,
        )


# ====================================================================
# ZAPPY (à gauche) — aile droite touche la tasse
# ====================================================================
ZAP_X, ZAP_Y = 16, 22
draw_zappy(px, ZAP_X, ZAP_Y)

# ====================================================================
# TASSE — rounded rectangle 14×17 (cols 30-43, rows 28-44)
# ====================================================================
mug_x, mug_y = 30, 28
mw, mh = 14, 17
corners_skip = {(0, 0), (mw - 1, 0), (0, mh - 1), (mw - 1, mh - 1)}

for dy in range(mh):
    for dx in range(mw):
        if (dx, dy) in corners_skip:
            continue
        ax, ay = mug_x + dx, mug_y + dy
        if dx == 0 or dx == mw - 1 or dy == 0 or dy == mh - 1:
            px(ax, ay, D)
        else:
            px(ax, ay, WHT)

# Ombre douce côté droit (donne du volume)
for dy in range(2, mh - 2):
    px(mug_x + mw - 2, mug_y + dy, WS)

# ====================================================================
# CAFÉ visible au sommet — rows 29-30
# ====================================================================
for x in range(32, 42):
    px(x, 29, CRD)
    px(x, 30, CR)
# Petits reflets sur la surface
px(34, 30, WS)
px(38, 30, WS)

# ====================================================================
# ANSE (handle) — rectangle creux à droite
# ====================================================================
hx, hy = 44, 32
hw, hh = 5, 8
for dy in range(hh):
    for dx in range(hw):
        if dx == 0 or dx == hw - 1 or dy == 0 or dy == hh - 1:
            px(hx + dx, hy + dy, D)

# ====================================================================
# LOGO "Z" stylisé en purple sur le côté de la tasse
# ====================================================================
z_rows = [
    "PPPPPP",
    ".....P",
    "....P.",
    "...P..",
    "..P...",
    "PPPPPP",
]
for dy, line in enumerate(z_rows):
    for dx, ch in enumerate(line):
        if ch == "P":
            px(34 + dx, 35 + dy, P)

# ====================================================================
# VAPEUR — 3 panaches sinueux au-dessus de la tasse
# ====================================================================
steam_a = [
    (33, 27), (33, 26), (32, 25), (32, 24), (33, 23), (33, 22),
    (34, 21), (34, 20), (33, 19), (32, 18), (32, 17), (33, 16),
    (33, 15), (34, 14), (33, 13), (32, 12), (33, 11), (33, 10),
    (33, 9),  (32, 8),
]
steam_b = [
    (37, 27), (37, 26), (38, 25), (38, 24), (37, 23), (36, 22),
    (37, 21), (37, 20), (38, 19), (38, 18), (37, 17), (36, 16),
    (37, 15), (37, 14), (38, 13),
]
steam_c = [
    (41, 27), (41, 26), (40, 25), (40, 24), (41, 23), (42, 22),
    (41, 21), (41, 20), (40, 19), (40, 18), (41, 17), (41, 16),
]

for x, y in steam_a:
    px(x, y, SM)
for x, y in steam_b:
    px(x, y, SM)
for x, y in steam_c:
    px(x, y, SM2)

# Quelques "halos" plus pâles
for (x, y) in [(34, 22), (31, 16), (35, 10), (39, 14), (43, 18)]:
    px(x, y, SM2)

# ====================================================================
# Sauve
# ====================================================================
ROOT.mkdir(parents=True, exist_ok=True)
out = ROOT / "zappy_coffee.png"
img.save(out, "PNG", optimize=True)
print("->", out, img.size)
