"""
Génère assets/illustrations/zappy_detective.png — Zappy détective
(loupe + carnet + "?") pour "le saviez-vous", tips, FAQ.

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

WHT   = (255, 255, 255, 255)
WS    = (224, 220, 224, 255)
GLS   = (200, 230, 255, 255)   # glass pale cyan
GLSH  = (245, 252, 255, 255)   # glass highlight
WOOD  = (155, 102,  53, 255)
WOOD2 = ( 95,  62,  30, 255)
LINE  = (170, 170, 195, 255)   # lignes du carnet
ACC   = (245, 200,  80, 255)   # accent doré (sparks "?")

img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
draw = ImageDraw.Draw(img)


def px(x, y, color):
    if 0 <= x < W_LOGICAL and 0 <= y < H_LOGICAL and color is not None:
        draw.rectangle(
            [x * SCALE, y * SCALE, (x + 1) * SCALE - 1, (y + 1) * SCALE - 1],
            fill=color,
        )


def grid(x0, y0, rows, palette):
    for dy, line in enumerate(rows):
        for dx, ch in enumerate(line):
            c = palette.get(ch)
            if c is not None:
                px(x0 + dx, y0 + dy, c)


# ====================================================================
# ZAPPY (à gauche)
# ====================================================================
ZAP_X, ZAP_Y = 5, 22
draw_zappy(px, ZAP_X, ZAP_Y)

# ====================================================================
# LOUPE — lentille circulaire + cadre + manche en bois
# Lentille centrée sur (45, 28), diamètre 13
# ====================================================================
lens_rows = [
    "....DDDDD....",   # row 23
    "..DDGGGGGDD..",   # row 24
    ".DGGGGGGGGGD.",   # row 25
    ".DGGGGGGGGGD.",   # row 26
    "DGGGGGGGGGGGD",   # row 27
    "DGGGGGGGGGGGD",   # row 28
    "DGGGGGGGGGGGD",   # row 29
    ".DGGGGGGGGGD.",   # row 30
    ".DGGGGGGGGGD.",   # row 31
    "..DDGGGGGDD..",   # row 32
    "....DDDDD....",   # row 33
]
lens_pal = {"D": D, "G": GLS, ".": None}
grid(39, 23, lens_rows, lens_pal)

# Reflet en haut-gauche de la lentille
for (x, y) in [(41, 25), (42, 25), (41, 26), (42, 26), (43, 24)]:
    px(x, y, GLSH)
# Reflet plus brillant (1 px WHT)
px(41, 25, WHT)

# ====================================================================
# MANCHE (diagonal vers le bas-droite)
# ====================================================================
# 2 px épais : WOOD au-dessus, WOOD2 en-dessous
for i in range(12):
    px(49 + i, 33 + i, WOOD)
    px(50 + i, 33 + i, WOOD)
    px(49 + i, 34 + i, WOOD2)

# Pommeau (épaississement à l'extrémité)
for (x, y) in [(60, 44), (61, 44), (60, 45), (61, 45), (62, 45), (62, 44)]:
    px(x, y, WOOD2)
for (x, y) in [(60, 43), (61, 43)]:
    px(x, y, WOOD)

# Anneau de fixation entre lentille et manche
px(49, 33, D); px(50, 33, D)
px(49, 34, D)

# ====================================================================
# POINT D'INTERROGATION flottant (entre Zappy et la loupe)
# ====================================================================
q_rows = [
    ".PPP.",
    "P...P",
    "....P",
    "...P.",
    "..P..",
    "..P..",
    ".....",
    "..P..",
]
qpal = {"P": P, ".": None}
grid(26, 13, q_rows, qpal)

# Petits éclats dorés autour du "?" (sparkles)
for (x, y) in [(24, 11), (32, 14), (34, 19), (22, 18)]:
    px(x, y, ACC)
# Croix sparkle 3-px
for (cx, cy) in [(34, 11)]:
    px(cx, cy, ACC)
    px(cx - 1, cy, ACC); px(cx + 1, cy, ACC)
    px(cx, cy - 1, ACC); px(cx, cy + 1, ACC)

# ====================================================================
# CARNET (notebook) ouvert sur le sol, au centre-bas
# 12 wide × 7 tall à (22, 47)
# ====================================================================
nb_rows = [
    "DDDDDDDDDDDD",
    "DwwwwwBwwwwD",   # reliure centrale (B = D)
    "DwLLLwBwLLLD",
    "DwLLLwBwLLLD",
    "DwLLLwBwLLLD",
    "DwLLLwBwLLLD",
    "DDDDDDDDDDDD",
]
nbpal = {"D": D, "w": WHT, "L": LINE, "B": D, ".": None}
grid(22, 47, nb_rows, nbpal)

# Petit crayon jaune posé à côté
for i in range(7):
    px(36 + i, 49, ACC)
    px(36 + i, 50, ACC)
# Mine du crayon
px(43, 49, D); px(43, 50, D)
# Gomme à l'autre bout
px(35, 49, R := (220, 38, 38, 255)); px(35, 50, R)

# ====================================================================
# Sauve
# ====================================================================
ROOT.mkdir(parents=True, exist_ok=True)
out = ROOT / "zappy_detective.png"
img.save(out, "PNG", optimize=True)
print("->", out, img.size)
