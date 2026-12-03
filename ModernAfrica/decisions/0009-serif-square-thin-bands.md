# 0009. Serif display, square shapes, thin monochrome bands

Date: 2026-12-03
Status: accepted (the user approved the design on 2026-12-03)

## Decision
- **Type:** a high-contrast serif for headings (Bodoni or Didot where installed, then Palatino,
  then Georgia), regular weight. A system sans for text. Buttons, labels and eyebrows are
  small uppercase with wide tracking. Still no webfonts.
- **Shape:** square corners (0 to 2px), hairline borders, no shadows except on dialogs. Tiles
  carry a 2px ink rule along the top.
- **Pattern:** one thin band of solid ink triangles (or blocks, lattice, chevrons) at an edge
  of the page. This is the one "African" mark left once colour is gone.

## Why
In black and white, character has to come from type and line. Elegant safari and retail
sites lean on a classic serif, generous white space and thin rules. A thin geometric band
keeps a nod to the region's wall painting without competing with the type.

Rejected: keeping the 14px rounded cards (reads as an app, not editorial), and bold
multi-colour bands (no longer fit).

A self-hosted open-licence serif would make headings look the same on every device. That
needs font files added to the site, so it is left for the user to decide.

Supersedes 0004, 0006 and 0007.

## Affects
`--font-*`, `--radius-*`, `--shadow-*`, `--band-*` tokens; `.band*`, `.tile`, `.btn`, `.card`
in `css/modernafrica.css`; `docs/02`, `04`, `06`.
