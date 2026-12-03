# Colour

Black and white (decisions/0008, accepted). Tokens: `--palette-*` (raw) and `--color-*`
(semantic) in `tokens/tokens.css`. Components use semantic tokens only.

## Palette

| Family | Values | Use |
|---|---|---|
| Paper | `#ffffff` | Light field and surfaces |
| Stone | `#f6f5f3` to `#85827d` | Alternate field, hover, hairlines, strong borders |
| Ink | `#111111` to `#616161` | Light text and fills |
| Night | `#0d0d0d` to `#2e2e2e` | Dark field, surfaces, borders |
| Fog | `#f4f4f4` to `#767676` | Dark text and borders |
| Red, green, amber | `#b3261e` / `#ff8a80`, `#2e6a3c` / `#8fd19e`, `#7a5600` / `#f0c35a` | Status glyphs only |

## Roles

| Role | Tokens |
|---|---|
| Field and surfaces. `--color-bg-alt` for a full-width section that needs setting apart. | `--color-bg`, `--color-bg-alt`, `--color-surface`, `--color-sunken`, `--color-hover` |
| Lines. Hairlines in `--color-border`; bold rules (tile tops, dividers, table heads) in `--color-rule`. | `--color-border*`, `--color-rule` |
| Text | `--color-text`, `--color-text-muted`, `--color-text-dim` |
| The accent is the ink: primary buttons, selection, focus. Text on it is `--color-on-accent`. | `--color-accent*`, `--color-on-accent`, `--color-focus-ring` |
| Pattern bands: ink, ground, mid grey | `--color-pattern-*` |
| Status, always with a glyph and words | `--color-status-*` |

## Measured contrast

From `python tools/contrast.py` (WCAG 2; 4.5 for body text, 3 for large text, icons and borders).

**Light**

| | paper | stone-50 | stone-100 | accent-soft | danger-soft |
|---|---|---|---|---|---|
| text ink | 18.88 | 17.33 | 16.00 | 16.72 | 16.62 |
| muted ink-700 | 9.29 | 8.53 | 7.87 | 8.23 | 8.18 |
| dim ink-600 | 6.19 | 5.68 | 5.25 | 5.48 | 5.45 |
| border stone-500 | 3.83 | 3.51 | 3.24 | 3.39 | 3.37 |
| ok green-700 | 6.48 | 5.94 | 5.49 | 5.73 | 5.70 |
| warning amber-700 | 6.65 | 6.10 | 5.63 | 5.89 | 5.85 |
| danger red-700 | 6.54 | 6.00 | 5.54 | 5.79 | 5.75 |

Paper on ink (primary button) 18.88; paper on red-700 (danger button) 6.54.

**Dark**

| | night-950 | night-900 | night-800 | accent-soft | danger-soft |
|---|---|---|---|---|---|
| text fog-50 | 17.67 | 16.45 | 14.99 | 13.40 | 13.52 |
| muted fog-300 | 11.14 | 10.38 | 9.45 | 8.45 | 8.53 |
| dim fog-400 | 7.25 | 6.75 | 6.15 | 5.50 | 5.55 |
| border fog-500 | 4.28 | 3.98 | 3.63 | 3.25 | 3.27 |
| ok green-300 | 10.90 | 10.15 | 9.25 | 8.27 | 8.34 |
| warning amber-300 | 11.72 | 10.91 | 9.94 | 8.89 | 8.96 |
| danger red-300 | 8.51 | 7.93 | 7.22 | 6.46 | 6.51 |

Night on fog-50 (primary button) 17.67; night on red-300 (danger button) 8.51.

Strong borders (stone-500, fog-500) are for lines and idle glyphs, not text.
