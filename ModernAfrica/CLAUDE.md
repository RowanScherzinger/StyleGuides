# CLAUDE.md

This folder is a style guide, not an app. There is nothing to build, run or test.
It is independent of the other guides in this repo: don't copy rules across from them.

## When editing this guide

- A decision has three homes, and all three change together:
  1. the value in `tokens/tokens.css`,
  2. the rule (when and how to use it) in the matching `docs/NN-*.md`,
  3. the reason in a new `decisions/NNNN-short-title.md`.
- Do not invent preferences. If you must fill a gap, label it *(Proposed)* in the doc and
  log it with `Status: proposed` in `decisions/`. Never write it up as if the user decided it.
- There are two variants: light (`:root`, the default) and dark (`:root[data-theme="dark"]`).
  Every semantic colour change is made in both.
- After changing any colour token, update `tools/contrast.py` to match, run it, and update
  the contrast tables in `docs/01-color.md`.
- Patterns are CSS gradients in `css/modernafrica.css` (`.band--*`) built only from the
  `--color-pattern-*` tokens. Motifs and glyphs are SVG masks (`--m`) on a 24px grid, filled.
  Add new ones to `docs/06-iconography.md` and the preview.
- Never load anything from another origin (fonts, images, scripts). Consuming apps run under a
  strict CSP.
- `examples/preview.html` must keep working in both variants: update it when tokens or classes change.
- Keep docs short and prescriptive.

## When applying this guide inside another project

1. Read `docs/00-principles.md` first, then the docs for what you are building.
2. Use tokens (`var(--...)`) for every colour, font size, space, radius, shadow and
   duration. A literal value in app CSS is a bug unless the guide allows it.
3. Prefer semantic tokens (`--color-accent`) over palette tokens (`--palette-ink`).
   Only semantic tokens switch with the variant.
   Text on an ink fill uses `--color-on-accent`.
4. If the guide is silent, ask the user, then record the answer here.
5. Black and white only (decisions/0008, the user's). The only colour is in status glyphs.
   Categories are told apart by fill (solid, outline, hatched, grey), never by colour.
   Exception: lines and markers drawn on a map or satellite image keep their colours
   (decisions/0010, the user's; docs/10-data-viz.md, "Maps").
6. One pattern band per screen at an edge, plus at most a thin footer band.
   Never a pattern behind text.
7. Headings in the serif at regular weight; labels and buttons in small tracked capitals.
8. Motifs (sun, acacia, ridge, diamond, calendar, cube) are decoration. Status glyphs are never decoration.
9. Keep it respectful: geometric and abstract. No masks, shields, tribal lettering fonts,
   animal-print textures or safari clichés.

Decisions 0002, 0003, 0008, 0009 and 0010 are the user's own. Everything else is proposed until the user confirms it, so
follow it, but raise anything that seems wrong.
