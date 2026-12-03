# 0006. Geometric pattern bands

Date: 2026-12-03
Status: superseded by 0009

## Decision
Decoration is a band: a strip of flat geometric pattern (triangles, blocks, lattice,
chevrons) between two bold ink rules. One or two per screen, at the edges. Built as CSS
gradients from the `--color-pattern-*` tokens.

## Why
Bold outlined geometry is what makes the look recognisably of the region, and confining it to
bands keeps the rest of the page clean. CSS gradients need no image files and pass a strict CSP.
Rejected: full-page patterned backgrounds (busy, hurt legibility) and photographic textures
such as mud cloth or animal print (kitsch).

## Affects
`.band*` in `css/modernafrica.css`, `--color-pattern-*` and `--band-*` tokens,
`docs/06-iconography.md`.
