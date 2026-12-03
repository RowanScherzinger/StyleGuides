# 0001. CSS custom properties as tokens

Date: 2026-12-03
Status: proposed

## Decision
Every value lives as a CSS custom property in `tokens/tokens.css`, in three layers: palette,
semantic, scales. Components use semantic tokens.

## Why
The first consumers are plain static pages with no build step, so tokens must work in raw CSS.
Same shape as the other guides in this repo, so it is familiar.

## Affects
`tokens/tokens.css`, every doc.
