# Components

Classes in `css/modernafrica.css`. Surfaces are flat and opaque (decisions/0007, proposed).

## Shape

| Token | Value | Use |
|---|---|---|
| `--radius-sm` | 4px | Focus outlines, small marks |
| `--radius-md` | 8px | Buttons, inputs |
| `--radius-lg` | 14px | Cards and tiles |
| `--radius-pill` | 999px | Chips |
| `--rule-width` | 2px | Ink rules on bands and dividers |

Shadows are soft and warm (`--shadow-sm` at rest, `--shadow-md` on hover). No offset hard shadows.

## Tile (`.tile`)

A card that is one big link, for launchers and dashboards. A 6px accent bar along the top,
a motif, a title, a line of description, and "Open →" at the bottom. Lifts 3px on hover.
`.tile--secondary` swaps terracotta for indigo. Use at most two colours of tile on a screen.

## Card (`.card`)

Surface, hairline border, `--radius-lg`, 24px padding. One eyebrow and one lead element.

## Buttons (`.btn`)

`--primary` (terracotta), `--secondary` (indigo), `--ghost` (outline), `--danger` (crimson),
`--icon` (square). 40px tall minimum. One primary per view.

## Chips (`.chip`)

Pills for categories. Neutral, `--accent`, `--secondary`. Not for status: use `.status`.

## Inputs (`.input`)

40px tall, `--border-strong` outline, surface fill. Focus shows the indigo ring.

## Divider (`.divider`)

An ink rule with a small terracotta diamond in the middle: `<div class="divider"><i></i></div>`.
Between major sections only.

## Status (`.status`)

A glyph plus words: `<span class="status"><span class="glyph glyph--ok"></span>Confirmed</span>`.
