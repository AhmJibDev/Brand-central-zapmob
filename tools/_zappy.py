"""
Mascotte Zappy canonique — fidèle au spritesheet `assets/mascots/owl_*.png`.

Sprite logique : 14 colonnes × 17 lignes.
À utiliser dans toutes les illustrations 8-bit pour garantir la cohérence.

Palette (exactes aux sprites mascotte) :
    P  corps purple primaire
    L  ailes light purple
    D  yeux / pattes
    Y  bec
"""

# Palette officielle
P = (147,  79, 235, 255)
L = (180, 130, 245, 255)
D = ( 50,  45,  75, 255)
Y = (255, 196,  61, 255)

PALETTE = {"P": P, "L": L, "D": D, "Y": Y, ".": None}

ZAPPY_ROWS = [
    "...PP....PP...",   # 0  tufts (oreilles)
    "...PP....PP...",   # 1
    "..PPPPPPPPPP..",   # 2  tête
    "..PPPPPPPPPP..",   # 3
    "..PDDPPPPDDP..",   # 4  yeux
    "..PDDPPPPDDP..",   # 5
    "LLPPPPYYPPPPLL",   # 6  ailes + bec
    "LLPPPPPPPPPPLL",   # 7  ailes
    "LLPPPPPPPPPPLL",   # 8  ailes
    "..PPPPPPPPPP..",   # 9  corps
    "..PPPPPPPPPP..",   # 10
    "..PPPPPPPPPP..",   # 11
    "...D..D..D....",   # 12 pattes (3)
    "...D..D..D....",   # 13
    "...D..D..D....",   # 14
    "...D..D..D....",   # 15
    "...D..D..D....",   # 16
]

ZAPPY_W = 14
ZAPPY_H = 17


def draw_zappy(px_fn, x0, y0, overrides=None, skip=None):
    """Dessine le Zappy canonique à (x0, y0) (coords logiques).

    px_fn(x, y, color) : place 1 pixel logique.
    overrides : dict {(dx, dy): color} pour repeindre certains pixels (chapeau, etc.).
    skip      : set {(dx, dy)} pour ne PAS dessiner un pixel (utile si masqué).
    """
    overrides = overrides or {}
    skip = skip or set()
    for dy, row in enumerate(ZAPPY_ROWS):
        for dx, ch in enumerate(row):
            if (dx, dy) in skip:
                continue
            if (dx, dy) in overrides:
                c = overrides[(dx, dy)]
                if c is not None:
                    px_fn(x0 + dx, y0 + dy, c)
                continue
            c = PALETTE.get(ch)
            if c is not None:
                px_fn(x0 + dx, y0 + dy, c)
