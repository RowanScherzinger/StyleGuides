# Typography

Tokens: `--font-*`, `--text-*`, `--weight-*`, `--leading-*`, `--tracking-*`.

## Typefaces *(Proposed, decisions/0004)*

| Token | Stack | Use |
|---|---|---|
| `--font-display` | Avenir Next, Segoe UI Variable Display, system | Headings, hero, big numbers |
| `--font-body` | system-ui | Everything else |
| `--font-mono` | ui-monospace | Codes and IDs only |

No webfonts. Never load fonts from another origin.

## Scale

12 / 14 / 16 (body) / 20 / 26 / 36, plus a fluid hero `--text-3xl` (40 to 64px).

## Rules *(Proposed)*

- Headings bold, tight leading (1.1), slight negative tracking.
- Eyebrows (`.eyebrow`): 12px, bold, uppercase, wide tracking, terracotta. One per card at most.
- Body 16px at 1.55. Never below 14px for anything people need to read.
- Numbers that line up (dates, counts) use `.num` (tabular figures).
- Sentence case everywhere except eyebrows.
