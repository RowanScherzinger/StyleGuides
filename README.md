# Style Guides

Visual style guides for my personal apps. No application code: each folder is a
self-contained guide (design tokens, shared CSS, rules and the reasons behind them)
that apps copy from.

| Guide | Look | For |
|---|---|---|
| [`JarvisApps/`](JarvisApps/README.md) | Iron Man style HUD: dark only, warm metallics, glass, monospace readouts | Home-lab dashboards and tools (web and Electron) |
| [`macOS/`](macOS/README.md) | The default macOS app look, partnering Win11: SF Pro, neutral greys, the system accent, Apple's system colours, sidebar and toolbar, Liquid Glass controls, light or dark to match the Mac | No app yet |
| [`ModernAfrica/`](ModernAfrica/README.md) | Modern, clean, African, in black and white: ink on white paper, a classic serif for headings, hairlines, one thin geometric band at the edge of a page. Light by default with an inverted dark variant | The Nyathi dashboard and calendar |
| [`PastelGirl/`](PastelGirl/README.md) | Very cute, soft and round: pinks and creams, dark by default with a light variant, frosted round cards, pills, hearts and sparkles | Planned: an optional theme in iPhone Explorer |
| [`Win11/`](Win11/README.md) | The default Windows 11 app look (Fluent): Segoe UI Variable, neutral greys, the system accent, light or dark to match Windows | Phone Explorer's default theme |
| [`Woodland/`](Woodland/README.md) | Soft, earthy and natural: moss greens on oat paper with bark ink, light by default with a night-forest dark variant, leaf, fern, pine, mushroom and acorn motifs | Larder |

Guides are independent. Each app names the guide it follows in its own `CLAUDE.md` (or the
guides it offers, if it lets the user pick a theme).

## Layout of a guide

Each guide follows the same shape:

```
<Guide>/
  README.md     what it is, who uses it, how to adopt it
  CLAUDE.md     rules for an agent editing or applying the guide
  tokens/       design tokens (single source of truth for values)
  css/          shared primitives built on the tokens
  docs/         one file per topic (colour, type, layout, components...)
  decisions/    one file per decision, with the reason
  examples/     a preview page that renders the guide
  tools/        checks, e.g. contrast (token values only, see below)
```

Shared code for the checks lives in the root `tools/` folder, not in each guide:

```
tools/
  wcag.py       WCAG contrast maths (hex, compositing, luminance, ratio, hue gap) and table printing
```

A guide's `tools/contrast.py` holds that guide's token values and imports the helpers from
`tools/wcag.py` by a path relative to itself, so it runs from any folder. If you copy a guide
out of this repo, copy `tools/wcag.py` with it.

## Adding a guide

Make a new top-level folder with the same layout, and add a row to the table above. Its
`tools/contrast.py` imports from `tools/wcag.py` rather than copying the helpers (copy the
first lines of an existing guide's script). Add a helper to `wcag.py` only when more than one
guide needs it, and check that every guide's script still gives the same output.
