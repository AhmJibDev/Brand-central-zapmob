"""
Génère assets/illustrations/zappy_instagram.png — vrai logo Instagram
(silhouette SVG rasterisée + gradient officiel) avec Zappy posé dessus
et des étincelles autour.

Fond transparent. Mascotte fidèle au spritesheet canonique.
"""

import io
import pathlib
import sys

import fitz                               # PyMuPDF — rasterisation SVG
import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from _zappy import draw_zappy, P, L, D, Y  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
SVG_PATH = ROOT / "assets" / "social" / "Instagram_logo_2022.svg"
OUT = ROOT / "assets" / "illustrations" / "zappy_instagram.png"

# ====================================================================
# Canevas final 720×600 (mêmes proportions que les autres illustrations)
# ====================================================================
W, H = 720, 600
WHT = (255, 255, 255, 255)
ACC = (255, 215, 100, 255)

canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))

# ====================================================================
# 1) RASTERISER LA SVG → SILHOUETTE PRÉCISE
#    (PyMuPDF rend la forme noire, on l'utilise comme masque alpha)
# ====================================================================
doc = fitz.open(str(SVG_PATH))
pix = doc[0].get_pixmap(matrix=fitz.Matrix(3, 3), alpha=True)
silhouette = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGBA")
arr = np.array(silhouette)

# Le SVG rendu par fitz est noir là où le logo est, transparent ailleurs.
# On considère "pixel logo" = (couleur noire ET alpha non nul).
logo_mask = ((arr[:, :, 0] < 80) & (arr[:, :, 3] > 80)).astype(np.uint8) * 255

# ====================================================================
# 2) GRADIENT INSTAGRAM OFFICIEL
#    Diagonale bas-gauche (violet) → haut-droite (jaune),
#    passant par rose, rouge et orange (palette extraite du SVG).
# ====================================================================
Hm, Wm = logo_mask.shape
ys, xs = np.indices((Hm, Wm), dtype=np.float32)
nx = xs / (Wm - 1)
ny = (Hm - 1 - ys) / (Hm - 1)           # 0 en bas, 1 en haut
t = (nx + ny) / 2.0                      # 0 = BL, 1 = TR

stops = [
    (0.00, (130,  11, 255)),  # purple
    (0.22, (177,   8, 245)),
    (0.40, (252,   1, 216)),  # pink
    (0.55, (255,   0,  95)),  # red
    (0.72, (254,  74,   5)),  # orange
    (1.00, (255, 204,   0)),  # yellow
]
r = np.zeros_like(t); g = np.zeros_like(t); b = np.zeros_like(t)
for i in range(len(stops) - 1):
    t1, c1 = stops[i]
    t2, c2 = stops[i + 1]
    m = (t >= t1) & (t <= t2)
    f = (t[m] - t1) / (t2 - t1)
    r[m] = c1[0] + f * (c2[0] - c1[0])
    g[m] = c1[1] + f * (c2[1] - c1[1])
    b[m] = c1[2] + f * (c2[2] - c1[2])

rgba = np.dstack([
    r.clip(0, 255).astype(np.uint8),
    g.clip(0, 255).astype(np.uint8),
    b.clip(0, 255).astype(np.uint8),
    logo_mask,
])
logo_full = Image.fromarray(rgba, "RGBA")

# ====================================================================
# 3) REDIMENSIONNER ET COLLER LE LOGO SUR LE CANEVAS
#    Logo placé en bas, laissant la place à Zappy debout dessus.
# ====================================================================
LOGO_SIZE = 380
logo = logo_full.resize((LOGO_SIZE, LOGO_SIZE), Image.LANCZOS)
logo_x = (W - LOGO_SIZE) // 2          # = 170
logo_y = H - LOGO_SIZE - 20            # = 200  (20 px de marge bas)
canvas.paste(logo, (logo_x, logo_y), logo)

# ====================================================================
# 4) ZAPPY (pixel-art) DEBOUT SUR LE LOGO — pieds sur le bord supérieur
# ====================================================================
ZAP_SCALE = 11
ZAP_W = 14 * ZAP_SCALE                 # 154
ZAP_H = 17 * ZAP_SCALE                 # 187
zap_x0 = (W - ZAP_W) // 2              # centré horizontalement
# Bas de Zappy posé sur le bord supérieur du logo (1 ligne logique de chevauchement
# pour que les pieds aient l'air ancrés et pas flottants).
zap_y0 = logo_y - ZAP_H + ZAP_SCALE     # = 200 - 187 + 11 = 24

zappy = Image.new("RGBA", (ZAP_W, ZAP_H), (0, 0, 0, 0))
zdraw = ImageDraw.Draw(zappy)


def zpx(x, y, color):
    """Place 1 pixel logique sur l'image Zappy au scale ZAP_SCALE."""
    if color is None:
        return
    zdraw.rectangle(
        [x * ZAP_SCALE, y * ZAP_SCALE,
         (x + 1) * ZAP_SCALE - 1, (y + 1) * ZAP_SCALE - 1],
        fill=color,
    )


draw_zappy(zpx, 0, 0)
canvas.paste(zappy, (zap_x0, zap_y0), zappy)

# ====================================================================
# 5) ÉTINCELLES (sparkles 4 branches) autour du logo
# ====================================================================
draw = ImageDraw.Draw(canvas)

def sparkle(cx, cy, length=22, thick=6, color=ACC):
    """Étincelle en + : 2 traits centrés sur (cx, cy)."""
    draw.rectangle([cx - length, cy - thick // 2, cx + length, cy + thick // 2],
                   fill=color)
    draw.rectangle([cx - thick // 2, cy - length, cx + thick // 2, cy + length],
                   fill=color)

def small_dot(cx, cy, r=4, color=WHT):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)


sparkle(120, 70,  length=22, color=ACC)
sparkle(610, 90,  length=26, color=WHT)
sparkle(60,  280, length=24, color=WHT)
sparkle(680, 280, length=22, color=ACC)
sparkle(40,  470, length=20, color=ACC)
sparkle(685, 480, length=22, color=WHT)

for (cx, cy) in [(220, 50), (510, 40), (40, 380), (700, 380),
                 (90, 200), (660, 200)]:
    small_dot(cx, cy, r=5, color=WHT)
for (cx, cy) in [(360, 30), (180, 110), (560, 130),
                 (30, 340), (690, 360)]:
    small_dot(cx, cy, r=4, color=ACC)

# ====================================================================
# 6) Sauve
# ====================================================================
OUT.parent.mkdir(parents=True, exist_ok=True)
canvas.save(OUT, "PNG", optimize=True)
print("->", OUT, canvas.size)
