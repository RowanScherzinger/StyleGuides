# 0004. System typefaces, no webfonts

Date: 2026-12-03
Status: superseded by 0009

## Decision
Display: a geometric-leaning system stack led by Avenir Next, then Segoe UI Variable Display.
Body: `system-ui`. No webfonts.

## Why
The first consumers run under a CSP that blocks other origins, and self-hosting fonts adds
files to every deploy. The character of this guide comes from colour and pattern, so a clean
system sans is enough. Rejected: "tribal" or hand-cut display faces, which turn into pastiche.

If a self-hosted face is wanted later, an open-licence geometric sans is the natural step.

## Affects
`--font-*` in `tokens/tokens.css`, `docs/02-typography.md`.
