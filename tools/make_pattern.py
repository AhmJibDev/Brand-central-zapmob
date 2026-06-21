"""
Render the ZapMob "Fond + motif" — beige #FAF8F5 with #E0DBD4 dots every 20px —
as a high-quality PNG for designers to download.
"""

import pathlib
from PIL import Image, ImageDraw

ROOT = str(pathlib.Path(__file__).resolve().parent.parent / "assets" / "patterns")

# Target a clean integer multiple of the 20px tile so the dot grid stays perfect.
# 2560 x 1440 = 128 x 72 tiles of 20px.
W, H = 2560, 1440
BG = (250, 248, 245)      # #FAF8F5
DOT = (224, 219, 212)     # #E0DBD4
STEP = 20
RADIUS = 0.8              # px — matches CSS radial-gradient

img = Image.new("RGB", (W, H), BG)
draw = ImageDraw.Draw(img)

# For RADIUS < 1 we render a tiny 1x1 grey pixel — same visual weight as the CSS dot.
# Better: draw a 2x2 dot for crispness at 2560 width.
r = 1
for y in range(0, H + 1, STEP):
    for x in range(0, W + 1, STEP):
        draw.ellipse((x - r, y - r, x + r, y + r), fill=DOT)

out = f"{ROOT}/zappy_pattern.png"
img.save(out, "PNG", optimize=True)
print("->", out, img.size)
