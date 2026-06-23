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

# === Palette (exact aux autres illustrations / spritesheet mascotte) ===
P    = (147,  79, 235, 255)   # Zappy primaire (corps)
L    = (180, 130, 245, 255)   # Zappy ailes (light purple)
D    = ( 50,  45,  75, 255)   # Yeux / pattes (dark — match owl sprite)
Y    = (255, 196,  61, 255)   # Bec (match owl sprite)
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
# ZAPPY CHEF (à gauche) — fidèle au spritesheet mascotte (owl_*.png)
#
# Le sprite mascotte canonique (32×32 logique) a :
#   - 2 tufts/oreilles (2 px de large, séparés de 4 px)
#   - tête 10 px large
#   - 2 yeux foncés (2 px × 2 lignes)
#   - bec jaune 2 px de large
#   - ailes light-purple (2 px × 3 lignes) qui dépassent du corps
#   - 3 pattes foncées (1 px), espacées de 2 px
# On garde ces proportions exactes et on ajoute toque + tablier.
# ====================================================================
palette = {
    "P": P, "L": L, "D": D, "Y": Y,
    "W": WHT, "s": WS, ".": None, " ": None,
}

zappy_rows = [
    "....WWWWWW....",   # 0  toque — sommet
    "...WWWWWWWW...",   # 1  toque — élargissement
    "..WWWWWWWWWW..",   # 2  toque — large
    ".WWWWWWWWWWWW.",   # 3  toque — max
    ".WWWWWWWWWWWW.",   # 4  toque — max
    ".WWWWWWWWWWWW.",   # 5  toque — max
    "..WWWWWWWWWW..",   # 6  toque — retrait
    "...ssssssss...",   # 7  ombre douce sous la toque
    "...WWWWWWWW...",   # 8  bande de la toque
    "...WWWWWWWW...",   # 9  bande de la toque
    "...PP....PP...",   # 10 tufts (oreilles owl) — col 3-4 et 9-10
    "...PP....PP...",   # 11 tufts
    "..PPPPPPPPPP..",   # 12 tête (10 large, cols 2-11)
    "..PPPPPPPPPP..",   # 13 tête
    "..PDDPPPPDDP..",   # 14 yeux (cols 3-4 et 9-10)
    "..PDDPPPPDDP..",   # 15 yeux
    "LLPPPPYYPPPPLL",   # 16 ailes (cols 0-1, 12-13) + bec (cols 6-7)
    "LLPWWWWWWWWPLL",   # 17 ailes + haut du tablier (bib)
    "LLPWWWWWWWWPLL",   # 18 ailes + tablier
    "..PWWWWWWWWP..",   # 19 corps + tablier
    "..PWWWWWWWWP..",   # 20 corps + tablier
    "..PPPPPPPPPP..",   # 21 bas du corps
    "...D..D..D....",   # 22 pattes — 3 pattes (cols 3, 6, 9)
    "...D..D..D....",   # 23 pattes
    "...D..D..D....",   # 24 pattes
    "...D..D..D....",   # 25 pattes
]
ZAP_X, ZAP_Y = 2, 17
grid(ZAP_X, ZAP_Y, zappy_rows, palette)

# Outline gris très doux sur la toque (pour qu'elle se voie sur fond blanc).
# On parcourt le sprite et on dessine WS sur les pixels transparents adjacents
# aux pixels blancs de la toque (rows 0..9 du sprite).
def is_toque_white(sx, sy):
    if 0 <= sy < 10 and 0 <= sx < 14:
        ch = zappy_rows[sy][sx]
        return ch == "W"
    return False

for sy in range(0, 11):
    for sx in range(-1, 15):
        # si la case courante est transparente mais une voisine est toque blanche → outline
        if is_toque_white(sx, sy):
            continue
        if any(is_toque_white(sx + dx, sy + dy)
               for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]):
            px(ZAP_X + sx, ZAP_Y + sy, WS)

# Petit cordon doré sur la bande de la toque (détail subtil)
px(ZAP_X + 4, ZAP_Y + 9, Y)
px(ZAP_X + 9, ZAP_Y + 9, Y)

# ====================================================================
# PELLE À PIZZA (peel) — manche tenu par l'aile droite
# Aile droite : abs cols 14-15, rows 33-35 (≃ ZAP_X+12..13, ZAP_Y+16..18)
# ====================================================================
# Manche en bois : 2 px d'épaisseur, de l'aile (col 16) à la pala (col 30)
for x in range(16, 31):
    px(x, 33, WOOD)
    px(x, 34, WOOD2)

# Pala (paddle plat) cols 30-44, rows 31-35 (5 px d'épaisseur)
for y in range(31, 36):
    for x in range(30, 45):
        # coins arrondis (haut/bas extrémité gauche)
        if (x == 30 and y in (31, 35)):
            continue
        if (x == 44 and y in (31, 35)):
            continue
        px(x, y, WOOD)
# Veines de bois plus foncées (centre)
for x in range(31, 44):
    px(x, 34, WOOD2)
px(35, 32, WOOD2); px(40, 33, WOOD2); px(37, 31, WOOD2)

# ====================================================================
# PIZZA SUR LA PALA — centrée à (37, 28), 7 wide × 6 tall
# Bas de pizza row 31 = repose sur la pala
# ====================================================================
pizza_rows = [
    "..CCC..",   # 0  abs row 25
    ".CSSSC.",   # 1  abs row 26
    "CSSSSSC",   # 2  abs row 27
    "CSSSSSC",   # 3  abs row 28
    "CSSSSSC",   # 4  abs row 29
    ".CSSSC.",   # 5  abs row 30
    "..CCC..",   # 6  abs row 31 (touche la pala)
]
ppal = {"C": CR, "S": SC, ".": None}
grid(34, 25, pizza_rows, ppal)

# Garnitures : pepperoni, fromage, basilic
# Fromage (jaune) — petites taches
px(36, 27, CH)
px(39, 29, CH)
px(38, 28, CH)
px(37, 30, CH)
# Pepperoni (rondelles rouge foncé)
px(36, 28, PE)
px(39, 27, PE)
px(38, 29, PE)
# Basilic (vert)
px(37, 28, HB)
px(38, 30, HB)
# Ombre de croûte (côté bas)
px(35, 30, CRD)
px(39, 30, CRD)
px(36, 31, CRD)
px(38, 31, CRD)

# ====================================================================
# Petite vapeur au-dessus de la pizza
# ====================================================================
for (x, y) in [(36, 23), (38, 22), (37, 24)]:
    px(x, y, SM)
for (x, y) in [(37, 20), (38, 19)]:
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
