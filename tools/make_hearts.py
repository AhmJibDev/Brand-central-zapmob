"""
Génère assets/illustrations/zappy_hearts.png — Zappy entouré de cœurs
flottants (remerciement communauté, post merci).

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
RED  = (239,  68,  68, 255)
RED2 = (185,  28,  28, 255)
PNK  = (255, 105, 180, 255)
PNK2 = (219,  39, 119, 255)
LPNK = (252, 165, 198, 255)
ACC  = (255, 215, 100, 255)

img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
draw = ImageDraw.Draw(img)


def px(x, y, color):
    if 0 <= x < W_LOGICAL and 0 <= y < H_LOGICAL and color is not None:
        draw.rectangle(
            [x * SCALE, y * SCALE, (x + 1) * SCALE - 1, (y + 1) * SCALE - 1],
            fill=color,
        )


HEART_SHAPES = {
    "big": [
        ".RR..RR.",
        "RRRRRRRR",
        "RRRRRRRR",
        "RRRRRRRR",
        ".RRRRRR.",
        "..RRRR..",
        "...RR...",
    ],
    "med": [
        ".RR.RR",
        "RRRRRR",
        "RRRRRR",
        ".RRRR.",
        "..RR..",
    ],
    "small": [
        ".R.R.",
        "RRRRR",
        ".RRR.",
        "..R..",
    ],
    "mini": [
        "R.R",
        "RRR",
        ".R.",
    ],
}


def heart(x0, y0, size, color, shade=None, hl=None):
    """Dessine un cœur. shade: pixel d'ombre 1 px (bord intérieur).
    hl: pixel highlight (reflet)."""
    rows = HEART_SHAPES[size]
    for dy, row in enumerate(rows):
        for dx, ch in enumerate(row):
            if ch == "R":
                px(x0 + dx, y0 + dy, color)
    if shade:
        if size == "big":
            for (dx, dy) in [(7, 1), (7, 2), (6, 3), (5, 4), (4, 5), (3, 6)]:
                px(x0 + dx, y0 + dy, shade)
        elif size == "med":
            for (dx, dy) in [(5, 1), (5, 2), (4, 3), (3, 4)]:
                px(x0 + dx, y0 + dy, shade)
    if hl:
        if size == "big":
            for (dx, dy) in [(1, 1), (2, 1), (1, 2)]:
                px(x0 + dx, y0 + dy, hl)
        elif size == "med":
            for (dx, dy) in [(1, 1), (2, 1)]:
                px(x0 + dx, y0 + dy, hl)
        elif size == "small":
            px(x0 + 1, y0 + 1, hl)
        elif size == "mini":
            px(x0 + 0, y0 + 1, hl)


def sparkle(cx, cy, big=False, color=WHT):
    """Étincelle en + (4 branches)."""
    px(cx, cy, color)
    px(cx - 1, cy, color); px(cx + 1, cy, color)
    px(cx, cy - 1, color); px(cx, cy + 1, color)
    if big:
        px(cx - 2, cy, color); px(cx + 2, cy, color)
        px(cx, cy - 2, color); px(cx, cy + 2, color)


# ====================================================================
# CŒURS placés autour de Zappy
# ====================================================================
heart(4,  3,  "big",  RED, shade=RED2, hl=LPNK)
heart(54, 5,  "med",  PNK, shade=PNK2, hl=WHT)
heart(35, 13, "small", RED, hl=LPNK)
heart(50, 26, "med",  P, shade=D, hl=L)
heart(12, 29, "small", PNK, hl=WHT)
heart(60, 44, "mini",  P)
heart(8,  46, "mini",  RED)
heart(24, 8,  "mini",  PNK)
heart(62, 18, "small", RED, hl=LPNK)

# ====================================================================
# ÉTINCELLES (sparkles dorées et blanches)
# ====================================================================
sparkle(47, 14, big=False, color=ACC)
sparkle(20, 22, big=False, color=WHT)
sparkle(58, 38, big=True,  color=WHT)
sparkle(28, 50, big=False, color=ACC)
sparkle(66, 28, big=False, color=WHT)
sparkle(2,  35, big=False, color=ACC)

# ====================================================================
# ZAPPY centré
# ====================================================================
ZAP_X, ZAP_Y = 29, 25
draw_zappy(px, ZAP_X, ZAP_Y)

# ====================================================================
# Sauve
# ====================================================================
ROOT.mkdir(parents=True, exist_ok=True)
out = ROOT / "zappy_hearts.png"
img.save(out, "PNG", optimize=True)
print("->", out, img.size)
