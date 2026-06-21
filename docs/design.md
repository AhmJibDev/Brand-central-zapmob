# Design System — ZapMob

Référence unique du design de l'application ZapMob (web + mobile-first).
Source de vérité : `tailwind.config.ts`, `src/styles/globals.css`, `components.json`,
les composants `src/components/ui/*` (shadcn) et `src/components/shared/*`.
La page vivante de démonstration est `src/pages/design-system.tsx`.

> Stack : Next.js (Pages Router) · TypeScript · Tailwind CSS · **shadcn/ui** (style `new-york`) · Radix UI · `lucide-react`.

---

## 1. Fondations

### 1.1 shadcn/ui

Configuration (`components.json`) :

| Clé | Valeur |
| --- | --- |
| `style` | `new-york` |
| `baseColor` | `neutral` |
| `cssVariables` | `true` |
| `iconLibrary` | `lucide` |
| `rsc` | `false` (Pages Router) |
| `tsx` | `true` |

Alias d'import :

```
@/components       → src/components
@/components/ui    → composants shadcn génériques
@/lib/utils        → utilitaires (cn, ...)
@/hooks            → hooks
```

Tous les composants `ui/` viennent de shadcn et restent **non modifiés dans leur API**.
La personnalisation passe par les variables CSS et la config Tailwind, **pas** par des overrides en dur.
Les composants métier vivent dans `src/components/shared/` et composent les primitives `ui/`.

### 1.2 Token de couleur : variables CSS

Les couleurs sémantiques sont des variables HSL définies dans `:root`
(`src/styles/globals.css`) et exposées à Tailwind via `hsl(var(--token))`.

| Token | HSL | Hex approx. | Usage |
| --- | --- | --- | --- |
| `--background` | `35 33% 97%` | `#FAF8F5` | Fond global (beige très clair) |
| `--foreground` | `220 47% 11%` | `#111827` | Texte principal (gris foncé) |
| `--card` | `0 0% 100%` | `#FFFFFF` | Fond des cartes |
| `--primary` | `261 80% 56%` | `#7035EB` | Couleur principale (violet) |
| `--primary-foreground` | `0 0% 100%` | `#FFFFFF` | Texte sur violet |
| `--secondary` | `220 13% 91%` | — | Surfaces secondaires |
| `--muted` | `200 20% 96%` | — | Fonds discrets |
| `--muted-foreground` | `220 9% 46%` | `#6B7280` | Texte secondaire (gris moyen) |
| `--accent` | `200 20% 96%` | — | Accent doux (hover) |
| `--destructive` | `4 80% 54%` | `#E8312D` | Erreur / destructif (rouge) |
| `--border` / `--input` | `220 13% 83%` | `#D1D5DB` | Bordures et champs |
| `--ring` | `261 80% 56%` | `#7035EB` | Anneau de focus |
| `--radius` | `0.75rem` | `12px` | Rayon de base |

> Le mode sombre est préparé (`darkMode: ["class"]`) mais aucun jeu de tokens `.dark`
> n'est encore défini. Toute couleur ajoutée doit l'être en tant que token, pas en hex en dur.

### 1.3 Palette de marque ZapMob

Couleurs de marque, définies en dur dans `tailwind.config.ts` (utilisables via classes Tailwind) :

| Classe Tailwind | Hex | Variante `light` (25%) | Rôle |
| --- | --- | --- | --- |
| `violet` | `#7035EB` | `violet-light` `rgba(112,53,235,.25)` | Couleur principale |
| `zap-blue` | `#0070FD` | `zap-blue-light` `rgba(0,112,253,.25)` | Action / déclencheur |
| `zap-green` | `#1CBF52` | `zap-green-light` `rgba(28,191,82,.25)` | Action / condition |
| `zap-orange` | `#FF8918` | `zap-orange-light` `rgba(255,137,24,.25)` | Condition / en attente |
| `zap-red` | `#E8312D` | — | Erreur |
| `zap-success` | `#1DAE4D` | — | Succès / validé |

Couleurs neutres de la charte : Blanc `#FFFFFF`, Gris foncé `#111827`,
Gris moyen `#6B7280`, Gris clair `#F5F9FC`, Fond app `#FAF8F5`.

**Règle :** pour les couleurs sémantiques (texte, bordure, fond, focus) utiliser les
tokens (`text-foreground`, `bg-background`, `border-input`…). Réserver les couleurs
de marque (`text-zap-blue`, `bg-zap-green/15`…) aux éléments métier (badges de statut,
types d'étapes, etc.).

### 1.4 Typographie

Police unique : **Montserrat**, chargée via `next/font/google` dans `src/pages/_app.tsx`
(`display: "swap"`, exposée en variable CSS `--font-montserrat`, fallback `system-ui, sans-serif`).
La variable est aussi appliquée sur `<body>` pour que les portails Radix (Dialog, Dropdown,
Tooltip, Toaster) héritent de la charte.

**Poids réellement chargés : `400`, `500`, `600`, `700`.**

| Usage | Classe | Poids | Notes |
| --- | --- | --- | --- |
| Titres / Sous-titres | `font-semibold` | 600 | Montserrat SemiBold |
| Labels, items de nav, onglets, badges, « En cours » | `font-medium` | 500 | Montserrat Medium |
| Texte courant, inputs | `font-normal` | 400 | Montserrat Regular |
| Emphase forte (rare) | `font-bold` | 700 | disponible mais peu utilisé |

Échelle de tailles réellement utilisée (px explicites, mobile-first) :

| Taille | Poids type | Usage observé |
| --- | --- | --- |
| `text-[28px]` | semibold | Titre de page sur desktop (`md:text-[28px]`) |
| `text-[24px]` | semibold | Titre de page `<h1>` |
| `text-[20px]` | semibold | Titre d'en-tête de sous-page (connecteurs) |
| `text-[18px]` | semibold | Titre de section (pages légales, détail) |
| `text-[17px]` | semibold | Titre de section `<h2>` |
| `text-[16px]` | semibold / normal | Titre de carte, corps, inputs, CTA |
| `text-[15px]` | semibold | Boutons secondaires de certaines pages |
| `text-[14px]` | normal / medium | Labels, texte secondaire, descriptions |
| `text-[13px]` | normal / medium | Bandeaux, sélecteurs de langue, mono |
| `text-[12px]` | normal / medium | Caption, aide, erreurs, badges de statut |
| `text-[11px]` | semibold | Pastilles de comptage (filtres) |
| `text-[48px]` | — | Emoji/icône d'`EmptyState` |

Utilitaires de texte employés : `leading-relaxed` (paragraphes longs),
`leading-snug` / `leading-[1.5]` (titres de cartes, éditeur), `line-clamp-1`/`line-clamp-2`
(troncature), `tabular-nums` (compteurs), `font-mono` (identifiants techniques).

> Remarque d'uniformisation : l'app mélange une échelle « px explicites » (`text-[16px]`…)
> et quelques tokens Tailwind (`text-sm`, `text-xs`) dans `src/features/**`. **Préférer
> l'échelle px ci-dessus** pour rester cohérent avec le reste de l'application.

### 1.5 Rayons, ombres, espacements

- **Rayon** : base `--radius` = `12px`. Tokens : `rounded-lg` (12px), `rounded-md` (10px),
  `rounded-sm` (8px). Boutons & inputs : `rounded-lg`. Badges/pills : `rounded-full`.
- **Cartes & conteneurs métier** : `rounded-[16px]` (ZapCard, StepCard, AppModal, modales)
  — plus arrondi que les primitives. La primitive `Card` (shadcn) utilise `rounded-xl` (12px).
  > **Écart à uniformiser** : deux conventions cohabitent (`rounded-xl` 12px vs `rounded-[16px]`).
  > Choisir une valeur unique pour les cartes (recommandé : `rounded-[16px]` côté métier).
- **Ombres** : `shadow` sur `Card`, `shadow-sm` → `hover:shadow-md` (`ZapCard`, effet de survol),
  `shadow-lg` sur popovers/dropdowns/dialogs. Pas d'ombres lourdes ailleurs.
- **Espacement vertical** : sections en `space-y-8`, contenus internes en
  `space-y-3`/`space-y-4`. Conteneur de page : `max-w-3xl mx-auto p-4`. Padding cartes/modales : `p-4`–`p-6`.

### 1.6 Fond & motif

Le `body` utilise un fond beige `#FAF8F5` avec un motif de points discret :

```css
background-image: radial-gradient(circle, #E0DBD4 0.8px, transparent 0.8px);
background-size: 20px 20px;
```

### 1.7 Animations & transitions

Plugin `tailwindcss-animate` actif. Keyframes maison dans `tailwind.config.ts`.

| Classe | Effet | Usage |
| --- | --- | --- |
| `animate-float` | flottement vertical doux (6s) | décor (branding) |
| `animate-float-slow` | flottement + léger scale (8s) | décor (branding) |
| `animate-spin` | rotation | spinners `Loader2` |
| `animate-pulse` | pulsation | `Skeleton` (`bg-primary/10`) |
| `animate-in` + `fade-in` / `zoom-in-*` / `slide-in-from-*` | entrée d'éléments | apparitions de contenu |

**Transitions par défaut** : `transition-colors` est la transition standard de l'app
(boutons, liens, onglets, items de nav, cartes interactives). Variantes : `transition-shadow`
(cartes au survol), `transition-opacity` (bouton de fermeture des dialogs).
Pas de durée custom sur les transitions de couleur (durée Tailwind par défaut).

**Animations d'entrée échelonnées** (ex. `early-access.tsx`) :
`animate-in fade-in slide-in-from-bottom-2 fill-mode-both duration-500` avec
`[animation-delay:Nms]` croissants (75, 150, 225, 300, 375 ms) pour un effet en cascade.

**Animations Radix (data-state)** : Dialog, Dropdown, Tooltip animent leur ouverture/fermeture
via `data-[state=open|closed]:animate-in|out` + `fade`/`zoom-95`/`slide-from-*` (durée `200ms`
sur les dialogs).

> Accessibilité : `animate-float`, `animate-float-slow` et `animate-in` sont désactivées
> sous `prefers-reduced-motion: reduce` (voir `globals.css`).

### 1.8 États interactifs (hover / active / focus)

Conventions récurrentes à réutiliser :

| Intention | Classes type |
| --- | --- |
| Survol surface neutre | `hover:bg-muted/50`, `active:bg-muted` |
| Survol surface violette | `hover:bg-primary/5`, `active:bg-primary/10` |
| Survol CTA plein | `hover:bg-primary/90`, `active:bg-primary/80` |
| Survol destructif | `hover:bg-destructive/90` (plein) / `hover:bg-zap-red/5` (outline) |
| Survol carte | `hover:shadow-md`, `hover:border-border` |
| Survol opacité | `hover:opacity-90` (surfaces déjà colorées) |
| Focus | `focus-visible:ring-2 focus-visible:ring-ring` (+ `ring-offset-2` sur dialogs) |
| Désactivé | `disabled:opacity-50` (+ `disabled:pointer-events-none`) |

---

## 2. Composants UI (shadcn — `src/components/ui/`)

### Button (`button.tsx`)

CTA mobile-first : par défaut **pleine largeur** et hauteur généreuse.

| Variant | Apparence |
| --- | --- |
| `default` | Violet plein (CTA principal) |
| `outline` | Bordure violette 2px, fond blanc (secondaire) |
| `ghost` | Transparent, texte violet |
| `destructive` | Rouge plein |
| `link` | Lien souligné au hover, sans hauteur fixe |

| Size | Dimensions |
| --- | --- |
| `default` | `h-[52px]`, pleine largeur — CTA principal |
| `sm` | `h-[44px]`, pleine largeur — secondaire |
| `icon` | `44×44px` — bouton icône |
| `xs` | `h-9` — usage inline compact |

Props additionnelles : `isLoading` (affiche un `Loader2` + désactive), `asChild` (Slot Radix).

```tsx
<Button>Créer un Zap</Button>
<Button variant="outline" size="sm">Annuler</Button>
<Button variant="ghost" size="icon"><ArrowLeft size={20} /></Button>
<Button isLoading>Chargement…</Button>
```

### Input (`input.tsx`)

Champ texte : `h-[48px]`, fond blanc, bordure `--input`, `text-[16px]`,
anneau de focus `--ring`. Pour l'état erreur, ajouter `className="border-destructive"`.

### Card (`card.tsx`)

`rounded-xl border bg-card shadow`. Sous-composants : `CardHeader`, `CardTitle`,
`CardDescription`, `CardContent`, `CardFooter` (padding `p-6`).

### Badge (`badge.tsx`)

`rounded-md`, variants `default` / `secondary` / `destructive` / `outline`.
> Pour les statuts de run, utiliser plutôt `RunStatusBadge` (voir §3).

### Autres primitives shadcn présentes

`dialog`, `dropdown-menu`, `tooltip`, `switch`, `textarea`, `separator`, `skeleton`.
Ajouter de nouvelles primitives via la CLI shadcn (style `new-york`) plutôt qu'à la main.

---

## 3. Composants métier (`src/components/shared/`)

### Logo (`Logo.tsx`)

`variant`: `full` (`/logo.svg`) | `icon` (`/logo-icon.svg`). `size`: `sm` | `md` | `lg`.

| size | full (w×h) | icon (w×h) |
| --- | --- | --- |
| `sm` | 100×24 | 20×20 |
| `md` | 140×32 | 28×28 |
| `lg` | 180×40 | 36×36 |

### FormField (`FormField.tsx`)

Wrapper de champ : `label` + zone optionnelle `rightLabel` (ex. « Mot de passe oublié ? »)
+ `children` (le contrôle) + `error` (texte `text-[12px] text-destructive`).

```tsx
<FormField label="Email">
  <Input type="email" placeholder="nom@example.com" />
</FormField>

<FormField label="Mot de passe" rightLabel={<Button variant="link">Oublié ?</Button>}>
  <PasswordInput placeholder="••••••••" />
</FormField>
```

### PasswordInput (`PasswordInput.tsx`)

Champ mot de passe avec bascule afficher/masquer.
Voir aussi `PasswordStrengthChecklist` pour le feedback de robustesse.

### RunStatusBadge (`RunStatusBadge.tsx`)

Badge `rounded-full` avec pastille colorée, piloté par `RunStatus`
(`@/types/run`). Couleurs de marque en fond à 15 %.

| Status | Libellé | Couleur |
| --- | --- | --- |
| `PENDING` | En attente | `zap-orange` |
| `RUNNING` | En cours | `zap-blue` |
| `SUCCEEDED` | Réussi | `zap-success` |
| `FAILED` | Échoué | `zap-red` |

### EmptyState (`EmptyState.tsx`)

État vide centré : `icon` (emoji ou node), `title`, `description`, `action`
(`label`, `onClick`, `icon`).

```tsx
<EmptyState
  icon="😶"
  title="Aucun Zap"
  description="Crée ton premier workflow d'automatisation !"
  action={{ label: "Créer un nouveau Zap", onClick: handleCreate,
            icon: <PlusCircle size={28} className="text-zap-green" /> }}
/>
```

### StepCard (`StepCard.tsx`)

Carte d'étape d'un Zap, `rounded-[16px] p-4`. Le **type d'étape porte une couleur de marque**
(cohérent avec le nuancier : déclencheur = bleu, action = vert, condition = orange) :

| `type` | Couleur | Label haut | État configuré |
| --- | --- | --- | --- |
| `trigger` | `zap-blue` | « Point de départ » | bordure `primary` + `bg-primary/5`, icône connecteur |
| `action` | `zap-green` | « Que doit-il se passer ? » | bordure `zap-green` + `bg-zap-green/5`, icône |
| `condition` | `zap-orange` | — | **fond plein `zap-orange`**, texte blanc, compact sans icône |

États : **non configuré** = bordure `border-2 border-dashed` de la couleur du type + `PlusCircle` ;
**configuré** = bordure pleine + fond teinté. Survol : `hover:bg-primary/10` / `hover:opacity-90`.

### ZapCard (`ZapCard.tsx`)

Carte de Zap dans la liste : `rounded-[16px] bg-white p-4 shadow-sm`,
`hover:shadow-md hover:border-border`. Contient icône connecteur (cercle `bg-primary/10`),
titre `text-[16px] font-semibold`, label « En cours » `text-zap-green` quand actif,
`Switch` (actif = `data-[state=checked]:bg-zap-green`), description tronquée `line-clamp-2`,
et footer date + lien « Voir ».

### AppModal (`AppModal.tsx`)

Modale générique unifiée (à utiliser pour **toutes** les modales). Basée sur `Dialog` shadcn.
`bg-white rounded-[16px] p-6`, largeur `max-w-[358px]` (mobile : marge 16px).
Props : `open`, `onOpenChange`, `showCloseButton` (défaut `true`, bouton X `ghost icon`),
`closeOnInteractOutside` (défaut `true` ; `false` pour forcer une action, ex. écran de succès),
`contentClassName`. Voir aussi `QuitZapModal` (confirmation de sortie).

### FilterTabs (`FilterTabs.tsx`) & RunsFilters

Onglets en pilules : `rounded-full px-4 py-1.5 text-[14px] font-medium`.
Actif = `bg-primary text-primary-foreground` ; inactif = `border border-border text-muted-foreground hover:bg-muted/50`.
`RunsFilters` ajoute une pastille de comptage `text-[11px] font-semibold rounded-full`.

### Chargement

- Spinner : `<Loader2 className="animate-spin text-primary" size={40} />`.
- Squelettes : `Skeleton` (ui, `animate-pulse bg-primary/10`), `PageSkeleton`, `LoadingPage`.

### Notifications (toasts)

Toasts via **`sonner`** (`<Toaster>` dans `_app.tsx`) : `position="top-center"`,
`richColors`, police Montserrat forcée. Utiliser `toast.success(...)` / `toast.error(...)`
pour le feedback (succès de connexion, erreurs OAuth, etc.). Messages en français.

### Autres composants shared

`QuitZapModal`, `MessageEditor`, `PasswordStrengthChecklist`, `PageError`, `PageSkeleton`,
`ErrorBoundary`. Features : `InstagramReconnectBanner`, `ProfileRow`, `RunRow`, `ConnectorIcon`,
vues de création de Zap (`SelectEventView`, `SelectActionView`, `SelectConnectorView`, `OAuthConnectView`).

### Layout (`src/components/layout/`)

`AppLayout`, `AuthLayout`, `Sidebar`, `BottomNav`, `AuthBrandingPanel`.
Navigation principale : `Sidebar` (desktop) + `BottomNav` (mobile).

---

## 4. Conventions & bonnes pratiques

1. **Mobile-first** : CTA pleine largeur, cibles tactiles ≥ 44px (`size="sm"`/`icon`).
2. **Couleurs** : tokens sémantiques d'abord ; couleurs de marque réservées au métier.
   Jamais de hex en dur dans les composants (sauf tokens centralisés).
3. **Composition** : composer les primitives `ui/` dans `shared/`, ne pas réécrire shadcn.
4. **`cn()`** (`@/lib/utils`) pour fusionner les classes conditionnelles.
5. **Icônes** : `lucide-react` uniquement, taille explicite (`size={20}`).
6. **Typographie** : Montserrat via `font-sans` ; tailles en `text-[Npx]` selon l'échelle §1.4.
7. **Accessibilité** : `focus-visible:ring-2 ring-ring`, respect de `prefers-reduced-motion`,
   labels associés aux champs via `FormField`.
8. **Nouveaux composants** : passer par la CLI shadcn (`new-york`) puis adapter via tokens.

---

## 5. Écarts détectés & uniformisation

Inspection du code réel : points où l'implémentation s'écarte du système et à harmoniser.

1. **Boutons réécrits à la main** : plusieurs pages recréent des boutons avec des classes
   brutes au lieu du composant `Button` :
   `src/pages/connectors/[id].tsx`, `src/pages/zaps/[id]/index.tsx`, `src/pages/settings.tsx`,
   `src/features/zaps/components/OAuthConnectView.tsx`.
   → Utiliser `<Button>` (variants `default` / `outline` / `destructive`) pour la hauteur,
   le focus, le `isLoading` et la cohérence.

2. **`bg-violet` vs `bg-primary`** : du code utilise `bg-violet` / `border-violet`
   (`#7035EB`) alors que `primary` pointe sur la même couleur. → Préférer le token
   sémantique `primary` partout (le jour où la marque change, un seul endroit à modifier).

3. **`bg-zap-red` vs `destructive`** : les actions destructives (déconnexion, suppression)
   utilisent `zap-red` en dur. `destructive` (`#E8312D`) est quasi identique.
   → Préférer `variant="destructive"` / les tokens `destructive`.

4. **Rayon des cartes** : `rounded-xl` (12px, primitive `Card`) coexiste avec
   `rounded-[16px]` (cartes métier). → Fixer une seule valeur.

5. **Échelle de texte** : `text-sm` / `text-xs` (tokens) apparaissent dans `src/features/**`
   à côté de l'échelle `text-[Npx]` dominante. → S'aligner sur l'échelle px (§1.4).

6. **Mode sombre** : `darkMode: ["class"]` est activé mais aucun jeu de tokens `.dark`
   n'existe. → Soit définir les tokens `.dark`, soit retirer l'option tant qu'elle n'est pas utilisée.

> Aucune couleur en dur (`#hex` / `rgb()`) n'a été trouvée dans `src/**/*.tsx` : toutes
> les couleurs passent par les tokens ou la palette de marque Tailwind — à préserver.

---

## 6. Page de démonstration

`src/pages/design-system.tsx` est une page vivante regroupant Logo, Buttons, Inputs,
RunStatusBadge, EmptyState et états de chargement. Marquée _« temporaire — à supprimer
après validation »_ : la garder synchronisée tant qu'elle existe, ce fichier `design.md`
restant la référence durable.
