# 0005. Colour roles: terracotta, indigo, ochre, acacia

Date: 2026-12-03
Status: superseded by 0008

## Decision
- Sand is the field, charcoal-umber ink is the text.
- Terracotta is the identity and the primary action.
- Indigo is the secondary voice and the info status.
- Ochre and acacia green appear in patterns, and as the warning and OK statuses.
- Crimson is danger only, kept bluer than terracotta.

## Why
Earth pigments (red and yellow ochre, clay) and indigo dye are the oldest colours of the region's
walls, cloth and pottery. A warm earth accent with one cool counterweight keeps the page
modern instead of all-brown. Rejected: the red-gold-green flag palette, which reads as
political and generic.

Terracotta and crimson are only about 28° of hue apart, so danger always carries a glyph and
words (measured in `docs/01-color.md`).

## Affects
Palette and semantic colour in `tokens/tokens.css`, `docs/01-color.md`, `tools/contrast.py`.
