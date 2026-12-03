# 0008. Black and white

Date: 2026-12-03
Status: accepted

## Decision
A black and white design, in the spirit of the clean South African retail and luxury safari
sites the user pointed to. White paper and near-black ink, with greys between. No brand colour.
Colour appears only as small status glyphs (red danger, green OK, amber warning).

## Why
The user's feedback on the first version: the terracotta, ochre and indigo palette did not
look good. They asked for a more black and white design. Supersedes 0005.

## Affects
Every colour token in `tokens/tokens.css`, `docs/01-color.md`, `tools/contrast.py`, the
pattern colours (now ink and ground only), and calendar categories (now told apart by fill
and outline, not colour: `docs/10-data-viz.md`).
