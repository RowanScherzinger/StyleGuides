# Patterns, motifs and glyphs

Bands and motifs decorate; glyphs mean something. Never swap them.

## Pattern bands (decisions/0009)

A thin strip of solid ink geometry on the ground colour. CSS gradients from `--color-pattern-*`.

| Class | Look | Use |
|---|---|---|
| `.band--triangles` | A row of ink triangles | Default: the top edge of a page |
| `.band--blocks` | Ink and grey panels with gaps | Section top |
| `.band--lattice` | Crossing diagonals | Small strips |
| `.band--chevrons` | A zigzag | Footers, with `.band--sm` |

Sizes: `.band--sm` (8px), default (14px), `.band--lg` (24px, hero only). `.band--ruled` adds a
hairline above and below.

- One band per screen, plus at most a thin footer band. Full width, at an edge.
- Never behind text or inside a card. Never animated.
- Bands invert with the variant (ink on white by day, white on ink at night).

## Motifs (decoration) *(Proposed)*

Filled SVG masks on a 24px grid, coloured by `currentColor`: `.motif .motif--sun`, `--acacia`,
`--ridge`, `--diamond`, `--calendar`, `--cube`, `--photo` (a framed ridge under the sun, for
photos and galleries). In ink, one per card.

## Status glyphs

`.glyph--ok`, `--warning`, `--danger`, `--info`, `--idle`. These are the only coloured marks in
the guide. Always beside words.
