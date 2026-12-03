# Components

Classes in `css/modernafrica.css`. Square, flat and outlined (decisions/0009, proposed).

## Shape

| Token | Value | Use |
|---|---|---|
| `--radius-md`, `--radius-lg` | 2px | Buttons, inputs, cards |
| `--radius-pill` | 999px | Chips only |
| `--border-width` | 1px | Hairlines |

No shadows at rest. `--shadow-lg` only on dialogs.

## Tile (`.tile`)

A card that is one big link: a 2px ink rule on top, hairline sides, a motif, a serif title, a
line of text, and an uppercase "Open →". On hover the whole border turns ink and the arrow moves.

## Card (`.card`)

White surface with a hairline border and 24px padding. One eyebrow, one lead element.

## Buttons (`.btn`)

Small uppercase tracked labels, 40px tall, square.
`--primary` (solid ink), `--ghost` (ink outline, fills on hover), `--quiet` (no border),
`--danger` (red, destructive only), `--icon` (40px square). One primary per view.

## Chips (`.chip`)

Outlined pills; `.chip--solid` for the selected one. Not for status.

## Forms

`.field` wraps a `.label` and an `.input` (also on `select` and `textarea`). Inputs are square
with a strong border; focus turns the border ink. Native pickers follow the page variant.

## Dialog (`.dialog`)

A native `<dialog>` with an ink border, `.dialog-body` and `.dialog-actions`. Destructive
actions inside take a second click to confirm; never use the browser's `confirm()`.

## Divider (`.divider`)

A hairline with a small ink diamond: `<div class="divider"><i></i></div>`.

## Status (`.status`)

A glyph plus words: `<span class="status"><span class="glyph glyph--ok"></span>Saved</span>`.
