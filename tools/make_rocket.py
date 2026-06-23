"""
Génère assets/illustrations/zappy_rocket.png — Zappy chevauchant une fusée
(thème : lancement, croissance, milestone).

Fond transparent. Mascotte fidèle au spritesheet canonique.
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

WHT  = (255, 255, 255, 255)
WS   = (224, 220, 224, 255)
R    = (220,  38,  38, 255)
R2   = (153,  27,  27, 255)
FY   = (255, 220,  92, 255)
FO   = (249, 115,  22, 255)
FR   = (239,  68,  68, 255)
WIN  = (110, 200, 255, 255)
WIN2 = ( 56, 132, 200, 255)
STAR = (255, 220, 100, 255)

img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
draw = ImageDraw.Draw(img)


def px(x, y, color):
    if 0 <= x < W_LOGICAL and 0 <= y < H_LOGICAL and color is not None:
        draw.rectangle(
            [x * SCALE, y * SCALE, (x + 1) * SCALE - 1, (y + 1) * SCALE - 1],
            fill=color,
        )


# ====================================================================
# ÉTOILES (dispersées dans le ciel)
# ====================================================================
def star(cx, cy, size=1, color=STAR):
    if size == 1:
        px(cx, cy, color)
    elif size == 2:
        # petite étoile +
        px(cx, cy, color)
        px(cx - 1, cy, color); px(cx + 1, cy, color)
        px(cx, cy - 1, color); px(cx, cy + 1, color)
    elif size == 3:
        # grande étoile
        for (dx, dy) in [(0, -2), (0, -1), (0, 0), (0, 1), (0, 2),
                         (-2, 0), (-1, 0), (1, 0), (2, 0)]:
            px(cx + dx, cy + dy, color)

stars = [
    (6, 5, 2), (15, 11, 1), (20, 3, 1), (60, 4, 2), (52, 10, 1),
    (66, 14, 1), (4, 18, 1), (12, 24, 1), (62, 22, 1), (66, 32, 1),
    (4, 36, 1), (8, 50, 1), (3, 44, 2), (66, 50, 1), (54, 56, 1),
    (24, 56, 1),
]
for cx, cy, s in stars:
    star(cx, cy, s)

# ====================================================================
# FUSÉE — cône, corps, hublot, ailerons
# Cône : rows 21-24
# Corps : rows 25-43
# ====================================================================

# --- Cône ---
cone_fill = {
    21: (32, 39),
    22: (31, 40),
    23: (30, 41),
    24: (30, 41),
}
for y, (x1, x2) in cone_fill.items():
    for x in range(x1, x2 + 1):
        px(x, y, R)

# Pointe + outline
px(35, 20, D); px(36, 20, D)
px(34, 21, D); px(37, 21, D)
px(33, 22, D); px(38, 22, D)
px(32, 23, D); px(39, 23, D)
px(31, 24, D); px(40, 24, D)
# Highlight bord gauche cône
px(33, 23, R2); px(34, 22, R2); px(35, 21, R2)

# --- Corps blanc rows 25-43 cols 30-41 ---
for y in range(25, 44):
    for x in range(30, 42):
        if x == 30 or x == 41:
            px(x, y, D)
        else:
            px(x, y, WHT)
# Ombre droite
for y in range(25, 44):
    px(40, y, WS)
# Bords haut/bas
for x in range(30, 42):
    px(x, 25, D); px(x, 43, D)

# --- Hublot (cercle) centré (35, 30) rayon ~3 ---
for y in range(27, 34):
    for x in range(32, 39):
        dx_, dy_ = x - 35, y - 30
        d = dx_ * dx_ + dy_ * dy_
        if d <= 6:
            px(x, y, WIN)
        elif d <= 11:
            px(x, y, WIN2)
# Reflet
px(33, 28, WHT)

# --- Bande rouge ---
for x in range(31, 41):
    px(x, 36, R)
    px(x, 37, R2)

# --- Boulons (petits dots) ---
for (cx, cy) in [(32, 40), (39, 40), (32, 26), (39, 26)]:
    px(cx, cy, WS)

# --- Aileron gauche ---
left_fin = {
    38: (29, 29),
    39: (28, 29),
    40: (27, 29),
    41: (26, 29),
    42: (26, 29),
    43: (26, 29),
}
for y, (x1, x2) in left_fin.items():
    for x in range(x1, x2 + 1):
        px(x, y, R)
# outline gauche
for y, (x1, x2) in left_fin.items():
    px(x1, y, D)
for x in range(26, 30):
    px(x, 43, D)
px(26, 41, D); px(26, 42, D)

# --- Aileron droit (miroir) ---
right_fin = {
    38: (42, 42),
    39: (42, 43),
    40: (42, 44),
    41: (42, 45),
    42: (42, 45),
    43: (42, 45),
}
for y, (x1, x2) in right_fin.items():
    for x in range(x1, x2 + 1):
        px(x, y, R)
for y, (x1, x2) in right_fin.items():
    px(x2, y, D)
for x in range(42, 46):
    px(x, 43, D)
px(45, 41, D); px(45, 42, D)

# ====================================================================
# FLAMMES (sous le corps)
# ====================================================================
flame_outer = {  # FO orange
    44: (30, 41),
    45: (30, 41),
    46: (31, 40),
    47: (31, 40),
    48: (32, 39),
    49: (32, 39),
    50: (33, 38),
    51: (34, 37),
    52: (35, 36),
}
for y, (x1, x2) in flame_outer.items():
    for x in range(x1, x2 + 1):
        px(x, y, FO)

flame_core = {  # FY jaune au centre
    44: (33, 38),
    45: (33, 38),
    46: (34, 37),
    47: (34, 37),
    48: (35, 36),
    49: (35, 36),
    50: (35, 36),
    51: (35, 36),
}
for y, (x1, x2) in flame_core.items():
    for x in range(x1, x2 + 1):
        px(x, y, FY)

# Étincelles rouges externes
for (x, y) in [(29, 47), (42, 47), (30, 50), (41, 50), (33, 54), (38, 54), (35, 55), (36, 55)]:
    px(x, y, FR)

# ====================================================================
# ZAPPY (au-dessus de la fusée, comme s'il chevauchait)
# ====================================================================
ZAP_X, ZAP_Y = 29, 4
draw_zappy(px, ZAP_X, ZAP_Y)

# ====================================================================
# Sauve
# ====================================================================
ROOT.mkdir(parents=True, exist_ok=True)
out = ROOT / "zappy_rocket.png"
img.save(out, "PNG", optimize=True)
print("->", out, img.size)
