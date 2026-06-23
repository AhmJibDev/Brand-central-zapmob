"""
Convert each 3x3 spritesheet (9 frames) into an animated GIF with timing
matching the CSS animation durations used in index.html.
"""

import os
import numpy as np
from PIL import Image

import pathlib
ROOT = str(pathlib.Path(__file__).resolve().parent.parent / "assets" / "mascots")

# spritesheet file -> total cycle duration in seconds (must match CSS)
SHEETS = {
    "owl_idle.png":     1.35,
    "owl_walk.png":     0.80,
    "owl_fly.png":      0.45,
    "owl_football.png": 0.60,
    "owl_magic.png":    0.70,
    "owl_success.png":  0.55,
    "owl_sleep.png":    1.80,
    "owl_confused.png": 0.90,
    "owl_notify.png":   0.50,
    "owl_dance.png":    0.60,
}

# Target frame size when exporting (upscale x4 for crisp pixel-art GIFs)
SCALE = 4

def slice_sheet(img):
    w, h = img.size
    fw, fh = w // 3, h // 3
    frames = []
    for row in range(3):
        for col in range(3):
            f = img.crop((col * fw, row * fh, (col + 1) * fw, (row + 1) * fh))
            frames.append(f)
    return frames, fw, fh

def make_gif(sheet_name, total_seconds):
    src = os.path.join(ROOT, sheet_name)
    img = Image.open(src).convert("RGBA")
    frames, fw, fh = slice_sheet(img)

    # upscale (nearest neighbour) to preserve pixel-art look at bigger sizes
    big_size = (fw * SCALE, fh * SCALE)
    frames = [f.resize(big_size, Image.NEAREST) for f in frames]

    duration_ms = max(20, int(round(total_seconds * 1000 / 9)))

    # GIF only supports 1-bit alpha (a single palette index marks transparent).
    # We quantize opaque pixels into a 255-colour adaptive palette, reserve index 255
    # for transparency, and force every transparent pixel to that index. Saving with
    # transparency=255 and disposal=2 keeps the background see-through on any surface.
    TRANS_IDX = 255
    out_frames = []
    for f in frames:
        q = f.convert("RGBA")
        alpha = q.split()[3]
        # hard threshold so we don't get a semi-opaque halo
        mask_arr = (np.array(alpha, dtype=np.uint8) > 128).astype(np.uint8) * 255

        # Quantize only RGB into 255 colours; leave index 255 for transparency.
        p = q.convert("RGB").quantize(colors=255, method=Image.MEDIANCUT, dither=Image.NONE)

        # Extend palette so index 255 exists (magenta — never displayed).
        pal = p.getpalette()
        if len(pal) < (TRANS_IDX + 1) * 3:
            pal = pal + [0] * ((TRANS_IDX + 1) * 3 - len(pal))
        pal[TRANS_IDX * 3 : TRANS_IDX * 3 + 3] = [255, 0, 255]

        # Force transparent pixels to index 255.
        idx_arr = np.array(p, dtype=np.uint8)
        idx_arr[mask_arr == 0] = TRANS_IDX
        p = Image.fromarray(idx_arr, mode="P")
        p.putpalette(pal)
        p.info["transparency"] = TRANS_IDX

        out_frames.append(p)

    out_path = os.path.join(ROOT, sheet_name.replace(".png", ".gif"))
    out_frames[0].save(
        out_path,
        save_all=True,
        append_images=out_frames[1:],
        duration=duration_ms,
        loop=0,
        disposal=2,
        transparency=TRANS_IDX,
        optimize=False,
    )
    print(f"-> {out_path}  ({duration_ms}ms/frame, 9 frames, {big_size[0]}x{big_size[1]})")

if __name__ == "__main__":
    for name, secs in SHEETS.items():
        make_gif(name, secs)
    print("done")
