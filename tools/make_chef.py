"""
Génère assets/illustrations/zappy_chef.png — Zappy en chef cuisinier
(toque + tablier) sortant une pizza d'un four à bois en briques.

Style identique aux autres illustrations : pixel-art au pas de 10px.
"""

import pathlib
import math
from PIL import Image, ImageDraw

ROOT = pathlib.Path(__file__).resolve().parent.parent / "assets" / "illustrations"
SCALE = 10
W_LOGICAL, H_LOGICAL = 72, 60
W, H = W_LOGICAL * SCALE, H_LOGICAL * SCALE

# === Palette (exact aux autres illustrations) ===
P    = (147,  79, 235, 255)   # Zappy primaire
L    = (180, 130, 245, 255)   # Zappy ailes (light)
D    = ( 60,  60,  78, 255)   # Yeux / pattes / contours
Y    = (251, 191,  36, 255)   # Bec
WHT  = (255, 255, 255, 255)
WS   = (224, 220, 224, 255)   # Ombre douce sous toque / tablier
DRK  = ( 30,  26,  62, 255)   # Intérieur four sombre

# Briques four
BR   = (194,  97,  70, 255)   # rouge brique
BR2  = (139,  58,  46, 255)   # mortier / ombre brique
BR3  = (220, 140, 100, 255)   # highlight brique

# Pierre base
STN  = ( 95,  88, 115, 255)
STND = ( 62,  56,  80, 255)
STNL = (140, 130, 160, 255)

# Feu
FY   = (255, 210,  92, 255)
FO   = (249, 115,  22, 255)
FR   = (239,  68,  68, 255)

# Bois
WOOD = (155, 102,  53, 255)
WOOD2= ( 95,  62,  30, 255)

# Pizza
CR   = (232, 179, 106, 255)   # croûte
CRD  = (180, 130,  60, 255)   # croûte ombre
SC   = (220,  38,  38, 255)   # sauce tomate
CH   = (251, 191,  36, 255)   # fromage
PE   = (139,  22,  22, 255)   # pepperoni
HB   = ( 50, 145,  60, 255)   # basilic

# Fumée
SM   = (240, 240, 245, 255)
SM2  = (210, 210, 220, 255)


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
            if ch in palette:
                px(x0 + dx, y0 + dy, palette[ch])


# ====================================================================
# FOUR À BOIS (à droite)
# ====================================================================

# Dôme demi-ellipse : centre (49, 42), demi-largeur 14, hauteur 24
DOME_CX, DOME_CY = 49, 42
DOME_RX, DOME_RY = 14, 24

def in_dome(x, y):
    if y > DOME_CY:
        return False
    dx = (x - DOME_CX) / DOME_RX
    dy = (y - DOME_CY) / DOME_RY
    return dx * dx + dy * dy <= 1.02

# Remplissage du dôme en briques
for y in range(18, 43):
    for x in range(33, 66):
        if in_dome(x, y):
            px(x, y, BR)

# Lignes de mortier horizontales (toutes les 3 rangées)
for y in [22, 25, 28, 31, 34, 37, 40]:
    for x in range(33, 66):
        if in_dome(x, y):
            px(x, y, BR2)

# Joints verticaux décalés brick-pattern (entre les lignes mortier)
brick_rows = [(20, 21), (23, 24), (26, 27), (29, 30), (32, 33), (35, 36), (38, 39), (41, 42)]
for idx, (r1, r2) in enumerate(brick_rows):
    offset = 0 if idx % 2 == 0 else 4
    for x in range(33 + offset, 66, 8):
        for y in (r1, r2):
            if in_dome(x, y):
                px(x, y, BR2)

# Highlight diagonal en haut à gauche du dôme
for (x, y) in [(40, 24), (41, 23), (42, 22), (43, 21), (44, 20),
               (39, 26), (40, 25), (41, 24), (42, 23),
               (38, 28), (39, 27)]:
    if in_dome(x, y):
        px(x, y, BR3)

# Bord extérieur du dôme : contour plus sombre
for y in range(18, 43):
    for x in range(33, 66):
        if in_dome(x, y):
            # check si voisin n'est pas dôme → bord
            if not (in_dome(x - 1, y) and in_dome(x + 1, y)
                    and in_dome(x, y - 1) and in_dome(x, y + 1)):
                px(x, y, BR2)

# ====================================================================
# OUVERTURE EN ARCHE
# ====================================================================
# Arche en haut (3 rangées) puis rectangle
arch = {
    33: (47, 55),
    34: (45, 57),
    35: (44, 58),
}
for r, (x1, x2) in arch.items():
    for x in range(x1, x2 + 1):
        px(x, r, DRK)

# Corps rectangulaire de l'ouverture
for y in range(36, 44):
    for x in range(44, 59):
        px(x, y, DRK)

# Bord intérieur clair (petit chanfrein gris pierre)
for y in range(36, 44):
    px(44, y, STND)
    px(58, y, STND)
px(45, 35, STND); px(57, 35, STND)
px(46, 34, STND); px(56, 34, STND)
px(47, 33, STND); px(55, 33, STND)

# ====================================================================
# FEU DANS LE FOUR
# ====================================================================
# Lit de braises rouge en bas, flammes orange et jaunes
for x in range(45, 58):
    px(x, 43, FR)
for x in range(46, 57):
    px(x, 42, FR)
# Flammes orange dansantes
for x in range(46, 57):
    px(x, 41, FO)
for x in [47, 48, 50, 51, 53, 54, 55]:
    px(x, 40, FO)
# Coeur jaune
for x in [48, 49, 51, 52, 54]:
    px(x, 40, FY)
px(49, 39, FY)
px(52, 39, FY)
px(50, 38, FO)
px(53, 38, FY)
# Quelques étincelles
px(50, 41, FY)
px(53, 41, FY)

# ====================================================================
# BASE EN PIERRE (sous le dôme)
# ====================================================================
# Base : cols 32-66, rows 43-54
for y in range(43, 55):
    for x in range(32, 67):
        px(x, y, STN)

# Top highlight
for x in range(32, 67):
    px(x, 43, STNL)
# Bordure foncée
for x in range(32, 67):
    px(x, 54, STND)
for y in range(43, 55):
    px(32, y, STND)
    px(66, y, STND)

# Joints de pierres (briques de taille)
# Range 46-47 et 50-51 : lignes verticales décalées
for y in [46, 50]:
    for x in range(33, 67):
        px(x, y, STND)

for y, offset in [(44, 0), (45, 0), (47, 5), (48, 5), (49, 5), (51, 0), (52, 0), (53, 0)]:
    for x in range(34 + offset, 66, 10):
        px(x, y, STND)

# Pile de bûches sous la base (touche food/cosy)
# Petite ouverture sombre
for y in range(50, 54):
    for x in range(36, 42):
        px(x, y, DRK)
# Bûches : ronds bruns avec cercles concentriques
for cx in [37, 40]:
    for y in range(51, 53):
        for x in range(cx, cx + 2):
            px(x, y, WOOD)
    px(cx, 51, WOOD2)
    px(cx + 1, 52, WOOD2)

# ====================================================================
# CHEMINÉE
# ====================================================================
# Corps cheminée cols 47-51, rows 12-18 (au-dessus du dôme)
for y in range(13, 19):
    for x in range(47, 52):
        px(x, y, BR)
# Couronnement (top rim)
for x in range(46, 53):
    px(x, 12, BR2)
# Mortier sur le corps
for y in [15, 17]:
    for x in range(47, 52):
        px(x, y, BR2)
# Highlight gauche
px(47, 13, BR3)
px(47, 14, BR3)

# ====================================================================
# FUMÉE
# ====================================================================
# 3 panaches dégradés, qui montent et dérivent légèrement à droite
smokes = [
    # (x_centre, y, rayon_x, rayon_y, couleur)
    (49, 10, 2, 1, SM),
    (51,  8, 2, 1, SM),
    (52,  6, 3, 2, SM2),
    (54,  3, 2, 1, SM2),
    (50,  1, 2, 1, SM2),
]
for cx, cy, rx, ry, c in smokes:
    for y in range(cy - ry, cy + ry + 1):
        for x in range(cx - rx, cx + rx + 1):
            dxn = (x - cx) / max(rx, 1)
            dyn = (y - cy) / max(ry, 1)
            if dxn * dxn + dyn * dyn <= 1.05:
                px(x, y, c)

# ====================================================================
# ZAPPY CHEF (à gauche)
# ====================================================================
palette = {
    "P": P, "L": L, "D": D, "Y": Y,
    "W": WHT, "s": WS, ".": None, " ": None,
}

zappy_rows = [
    ".....WWWWWW...",   # 0  toque puff (compact)
    "....WWWWWWWW..",   # 1  puff
    "...WWWWWWWWWW.",   # 2  puff plus large
    "..WWWWWWWWWWWW",   # 3  puff max
    "..WWWWWWWWWWWW",   # 4  puff max
    "..WWWWWWWWWWWW",   # 5  puff max
    "...WWWWWWWWWW.",   # 6  puff retrait
    "....WWWWWWWW..",   # 7  puff base
    ".....ssssss...",   # 8  ombre (sépare puff/bande)
    ".....WWWWWW...",   # 9  bande étroite
    ".....WWWWWW...",   # 10 bande étroite
    ".....PPPP.....",   # 11 sommet tête
    "....PPPPPP....",   # 12 tête
    "...LPDPPDPL...",   # 13 tête + yeux + ailes
    "...LPPYYPPL...",   # 14 tête + bec
    "....PWWWWWP...",   # 15 cou + haut tablier (bib + sangles)
    "...PPWWWWPP...",   # 16 corps + tablier
    "...PPWWWWPP...",   # 17 tablier
    "...PPWWWWPP...",   # 18 tablier
    "...PPWWWWPP...",   # 19 tablier
    "....PPPPPP....",   # 20 bas du corps
    ".....D..D.....",   # 21 pattes
    ".....D..D.....",   # 22
    ".....D..D.....",   # 23
]
ZAP_X, ZAP_Y = 3, 17
grid(ZAP_X, ZAP_Y, zappy_rows, palette)

# Petite bande dorée (cordon de toque) — détail subtil
for x in range(9, 13):
    px(x, 27, Y if x in (9, 12) else WS)

# ====================================================================
# PELLE À PIZZA (peel) — manche tenu par l'aile droite (col 13, abs row 30)
# ====================================================================
# Manche : 2 px d'épaisseur, de l'aile (col 14) jusqu'au début de la pala (col 30)
for x in range(14, 31):
    px(x, 30, WOOD)
    px(x, 31, WOOD2)

# Pala (palette plate) cols 30-44, rows 28-32 (5 px d'épaisseur, coins arrondis)
for y in range(28, 33):
    for x in range(30, 45):
        # arrondi aux 4 coins
        if (x == 30 and y in (28, 32)) or (x == 44 and y in (28, 32)):
            continue
        if (x == 31 and y == 28) or (x == 31 and y == 32):
            pass  # garder rempli
        px(x, y, WOOD)
# Veines de bois plus foncées
for x in range(31, 44):
    px(x, 31, WOOD2)
px(35, 29, WOOD2); px(40, 30, WOOD2); px(37, 28, WOOD2)

# ====================================================================
# PIZZA SUR LA PALA (centrée à (37, 25), 7 wide × 6 tall)
# ====================================================================
pizza_rows = [
    "..CCC..",   # 0  abs row 22
    ".CSSSC.",   # 1  abs row 23
    "CSSSSSC",   # 2  abs row 24
    "CSSSSSC",   # 3  abs row 25
    "CSSSSSC",   # 4  abs row 26
    ".CSSSC.",   # 5  abs row 27
    "..CCC..",   # 6  abs row 28 (touche la pala)
]
ppal = {"C": CR, "S": SC, ".": None}
grid(34, 22, pizza_rows, ppal)

# Garnitures : pepperoni, fromage, basilic
# Fromage (jaune) — petites taches
px(36, 24, CH)
px(39, 26, CH)
px(38, 25, CH)
px(37, 27, CH)
# Pepperoni (rondelles rouge foncé)
px(36, 25, PE)
px(39, 24, PE)
px(38, 26, PE)
# Basilic (vert)
px(37, 25, HB)
px(38, 27, HB)
# Ombre de croûte (côté bas)
px(35, 27, CRD)
px(39, 27, CRD)
px(36, 28, CRD)
px(38, 28, CRD)

# ====================================================================
# Petite vapeur au-dessus de la pizza
# ====================================================================
for (x, y) in [(36, 20), (38, 19), (37, 21)]:
    px(x, y, SM)
for (x, y) in [(37, 17), (38, 16)]:
    px(x, y, SM2)

# ====================================================================
# SOL POINTILLÉ
# ====================================================================
for x in range(8, 65, 2):
    px(x, 56, D)

# ====================================================================
# SAVE
# ====================================================================
ROOT.mkdir(parents=True, exist_ok=True)
out = ROOT / "zappy_chef.png"
img.save(out, "PNG", optimize=True)
print("->", out, img.size)
