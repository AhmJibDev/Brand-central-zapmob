"""
Convert each 3x3 spritesheet (9 frames) into an animated GIF with timing
matching the CSS animation durations used in index.html.
"""

import os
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

    # GIF needs palette mode. Use a flat white background -> animation gif works for general usage.
    # To preserve some transparency we use mode='P' with transparency index.
    out_frames = []
    for f in frames:
        # composite onto transparent bg, then convert to P with adaptive palette
        # Pillow handles transparency in GIF via the "transparency" key.
        # Use Image.quantize to reduce colour bleed.
        q = f.convert("RGBA")
        # split alpha; binary alpha for GIF transparency
        alpha = q.split()[3]
        mask = alpha.point(lambda a: 255 if a > 128 else 0)
        # paste RGB onto a fully-transparent "white" canvas first (avoid black bleeding through)
        bg = Image.new("RGBA", q.size, (255, 255, 255, 0))
        bg.paste(q, mask=mask)
        p = bg.convert("RGB").quantize(colors=128, method=Image.MEDIANCUT)
        # add transparency: assign palette index 0 as transparent for any pixel where mask==0
        # simpler: paste onto white solid, no transparency (works on any bg)
        out_frames.append(p)

    out_path = os.path.join(ROOT, sheet_name.replace(".png", ".gif"))
    out_frames[0].save(
        out_path,
        save_all=True,
        append_images=out_frames[1:],
        duration=duration_ms,
        loop=0,
        disposal=2,
        optimize=False,
    )
    print(f"-> {out_path}  ({duration_ms}ms/frame, 9 frames, {big_size[0]}x{big_size[1]})")

if __name__ == "__main__":
    for name, secs in SHEETS.items():
        make_gif(name, secs)
    print("done")
