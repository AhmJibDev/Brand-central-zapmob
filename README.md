# ZapMob — Charte de marque & design system

Page statique unique présentant la charte de marque ZapMob/Zappy et le design system associé.
Aucun outil de build : un simple `index.html` autoporté avec ses assets.

## Lancer en local

Ouvrir `index.html` dans un navigateur, ou servir le dossier :

```bash
python3 -m http.server 8000
# puis ouvrir http://localhost:8000
```

## Structure

```
.
├── index.html            # Page unique (HTML + CSS + JS inline)
├── README.md
├── .gitignore
├── assets/
│   ├── logos/            # logo.svg, logo-icon.svg
│   ├── mascots/          # owl_*.png (spritesheets 3x3) + owl_*.gif (animés)
│   ├── illustrations/    # zappy_booth.png, zappy_phone.png, zappy_pirate.png, zappy_tree.png
│   ├── patterns/         # zappy_pattern.png (fond + motif HD)
│   └── social/           # Instagram_logo_2022.svg, Meta_Platforms_logo.svg (réserve)
├── docs/
│   └── design.md         # Notes design / brief original
└── tools/
    ├── make_gifs.py      # Génère les GIFs animés depuis les spritesheets
    └── make_pattern.py   # Rend le PNG "fond + motif" en haute qualité
```

## Régénérer les assets (optionnel)

Les GIFs et le motif sont déjà versionnés. Pour les régénérer :

```bash
pip install pillow
python3 tools/make_gifs.py     # depuis assets/mascots/*.png -> *.gif
python3 tools/make_pattern.py  # -> assets/patterns/zappy_pattern.png
```

Les scripts détectent automatiquement les bons dossiers `assets/`.

## Déploiement

Aucun build. Pousser le contenu du dossier tel quel sur n'importe quel hébergeur statique
(Netlify, Vercel, GitHub Pages, S3+CloudFront, OVH…).
