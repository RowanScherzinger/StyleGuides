# Colour

Tokens: `--palette-*` (raw) and `--color-*` (semantic) in `tokens/tokens.css`.
Components use semantic tokens only: they are what switches between light and dark.

## Palette *(Proposed, decisions/0005)*

| Family | Key value | Use |
|---|---|---|
| Sand | `#f4ede1` | `--palette-sand-50` to `-600`: light field and surfaces, dark-variant text |
| Ink | `#221c18` | `--palette-ink-900` to `-500`: light-variant text |
| Night | `#15120f` | `--palette-night-950` to `-700`: dark field and surfaces |
| Terracotta | `#a4472b` light / `#e07a52` dark | The identity: primary actions, links, eyebrows |
| Indigo | `#2f4377` / `#a7b6e6` | Secondary voice, focus ring, info status |
| Ochre | `#7a5208` ink, `#d9a23a` pattern / `#e7b955` dark | Pattern colour, warning status |
| Acacia | `#3d6633` / `#a5cf8f`, `#5f8a4f` pattern | Pattern colour, OK status |
| Crimson | `#a3173a` / `#ff8095` | Danger only |

Pairs are light-variant ink / dark-variant tone.

## Roles *(Proposed)*

| Colour | Role | Tokens |
|---|---|---|
| **Sand / night** | Field, surfaces, borders | `--color-bg`, `--color-surface`, `--color-sunken`, `--color-border*` |
| **Ink / sand** | Text. Ink in light, sand in dark. | `--color-text*` |
| **Terracotta** | Primary buttons, links, eyebrows, the tile accent bar. `--color-accent` for fills, `--color-accent-text` for words. | `--color-accent*` |
| **Indigo** | Secondary buttons and tiles, focus ring, info | `--color-secondary*`, `--color-focus-ring` |
| **Pattern set** | Bands only: terracotta, ochre, indigo, acacia on sand, ink rules. The same in both variants. | `--color-pattern-*` |
| **Crimson** | Errors and destructive actions. Nothing else. | `--color-status-danger`, `--color-danger-soft` |

**Text on fills.** On terracotta use `--color-on-accent`: sand in light (5.6:1), night in dark
(6.3:1). On an ochre pattern block, ink (7.4:1); never sand.

## Status

| Status | Light | Dark | Glyph |
|---|---|---|---|
| OK | acacia ink | acacia-300 | ticked circle |
| Warning | ochre ink | ochre-300 | triangle |
| Danger | crimson-700 | crimson-300 | crossed octagon |
| Info | indigo-700 | indigo-300 | circled i |
| Idle | ink-500 | sand-600 | small dot |

## Measured contrast

From `python tools/contrast.py` (WCAG 2 ratios; 4.5 for body text, 3 for large text and icons).

**Light**

| Text | bg | surface | sunken | accent-soft | danger-soft |
|---|---|---|---|---|---|
| text ink-900 | 14.47 | 15.88 | 12.99 | 13.42 | 13.41 |
| muted ink-700 | 8.37 | 9.19 | 7.52 | 7.76 | 7.76 |
| dim ink-600 | 5.75 | 6.31 | 5.16 | 5.33 | 5.33 |
| accent-text terra-700 | 6.72 | 7.37 | 6.03 | 6.23 | 6.23 |
| terra-600 fill | 5.13 | 5.64 | 4.61 | 4.76 | 4.76 |
| indigo-700 | 8.24 | 9.05 | 7.40 | 7.64 | 7.64 |
| ok acacia ink | 5.74 | 6.30 | 5.15 | 5.32 | 5.32 |
| warning ochre ink | 5.94 | 6.52 | 5.33 | 5.51 | 5.51 |
| danger crimson | 6.58 | 7.23 | 5.91 | 6.11 | 6.10 |
| idle ink-500 | 3.68 | 4.04 | 3.30 | 3.41 | 3.41 |

**Dark**

| Text | bg | surface | raised | accent-soft | danger-soft |
|---|---|---|---|---|---|
| text sand-100 | 16.04 | 14.67 | 13.29 | 11.54 | 11.56 |
| muted sand-400 | 9.83 | 8.99 | 8.14 | 7.07 | 7.09 |
| dim sand-500 | 6.32 | 5.78 | 5.24 | 4.55 | 4.56 |
| accent-text terra-300 | 9.00 | 8.23 | 7.46 | 6.48 | 6.49 |
| terra-400 fill | 6.29 | 5.75 | 5.21 | 4.53 | 4.53 |
| indigo-300 | 9.31 | 8.51 | 7.72 | 6.70 | 6.71 |
| ok acacia-300 | 10.59 | 9.69 | 8.78 | 7.63 | 7.64 |
| warning ochre-300 | 10.19 | 9.32 | 8.45 | 7.34 | 7.35 |
| danger crimson-300 | 7.80 | 7.13 | 6.46 | 5.61 | 5.62 |
| idle sand-600 | 4.60 | 4.21 | 3.82 | 3.31 | 3.32 |

Idle is for glyphs and borders only (3:1), not body text.

**Separation.** Terracotta vs crimson: 29° of hue in light, 27° in dark. Terracotta vs ochre:
25° / 24°. Close, so danger and warning always carry their glyph and words.
