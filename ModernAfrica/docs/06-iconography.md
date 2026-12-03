# Patterns, motifs and glyphs

Three kinds of mark, never swapped: bands and motifs decorate, glyphs mean something.

## Pattern bands *(Proposed, decisions/0006)*

A strip of flat geometry between two 2px ink rules. CSS gradients from `--color-pattern-*`.

| Class | Look | Use |
|---|---|---|
| `.band--triangles` | Upward triangles, terracotta and ochre | Default: the top edge of a page |
| `.band--blocks` | Flat panels of terracotta, sand, ochre and indigo split by ink | Hero or section top |
| `.band--lattice` | Crossing terracotta and indigo diagonals | Sparingly: small strips |
| `.band--chevrons` | A terracotta zigzag | Footers, with `.band--sm` |

Sizes: `.band--sm` (12px), default (24px), `.band--lg` (40px, hero only).

Rules:
- One or two bands per screen, at edges. Full width, outside the content column.
- Never behind text, never inside a card body, never animated.
- Pattern colours stay the same in dark mode: a band is a painted object, not a surface.

`.field-dots` is a faint dot grid for large empty areas (an empty state, a hero backdrop).

## Motifs (decoration) *(Proposed)*

Filled SVG masks on a 24px grid, coloured by `currentColor`: `.motif .motif--sun`, `--acacia`,
`--ridge`, `--diamond`, `--calendar`, `--cube`. One motif per card, in the accent or secondary text colour.

## Status glyphs

`.glyph--ok` (ticked circle), `--warning` (triangle), `--danger` (crossed octagon),
`--info` (circled i), `--idle` (dot). Each sets its own status colour. Always beside words.
Never used as decoration.
