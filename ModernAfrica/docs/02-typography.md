# Typography

Tokens: `--font-*`, `--text-*`, `--weight-*`, `--leading-*`, `--tracking-*`.

## Typefaces *(Proposed, decisions/0009)*

| Token | Stack | Use |
|---|---|---|
| `--font-display` | Bodoni 72, Didot, Bodoni MT, Iowan Old Style, Palatino Linotype, Georgia | Headings, hero, big numbers. Regular weight. |
| `--font-body` | system-ui | Everything else |
| `--font-mono` | ui-monospace | Codes and links to copy |

No webfonts, and never fonts from another origin. The display face differs by device (Didot
on Apple, Palatino on Windows); both are classic high-contrast serifs.

## Scale

12 / 14 / 16 (body) / 20 / 28 / 40, plus a fluid hero `--text-3xl` (44 to 80px).

## Rules *(Proposed)*

- Headings in the serif at regular weight, tight leading. Never bold the serif.
- Labels, eyebrows and buttons: 12px sans, medium weight, uppercase, tracked 0.18em
  (`.eyebrow`, `.label`, `.btn`). Keep them to a few words.
- Body 16px at 1.6. Nothing people need to read below 14px.
- Dates and counts that line up use `.num` (tabular figures).
- Sentence case for headings and text.
