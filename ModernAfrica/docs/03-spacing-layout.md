# Spacing and layout

Tokens: `--space-1` to `--space-8` (4, 8, 12, 16, 24, 32, 48, 64px), `--content-max` (72rem),
`--reading-max` (40rem).

## Rules *(Proposed)*

- Roomy: 24px inside cards, 16 to 24px between cards, 32 to 48px between sections.
- Centre content in `.wrap` (max 72rem, 24px side padding).
- Bands run full width, edge to edge, outside `.wrap`.
- Prose stays under `--reading-max`.
- Grids use `repeat(auto-fit, minmax(15rem, 1fr))` so they fold to one column on phones without breakpoints.

## Breakpoints *(Proposed)*

- Phone: under 640px. One column, 16px side padding, bands drop to `--band-sm`.
- Tablet and up: as designed.

Design phone first: the family uses these pages on phones.
