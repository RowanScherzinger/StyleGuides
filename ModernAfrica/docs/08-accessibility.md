# Accessibility

- Body text 4.5:1 or better in both variants; every text token passes (see `01-color.md`).
- Focus: a 2px indigo ring with 3px offset on `:focus-visible`. Never remove it.
- Status is never colour alone: glyph plus words. Terracotta, ochre and crimson sit close in hue.
- Bands are decorative: give them no text and no role (`<span class="band ...">` is ignored by screen readers).
- Motifs inside links are decorative; the link text names the destination.
- Touch targets at least 40px.
- `prefers-reduced-motion` is honoured by the shared CSS.
