# 0003. Light default, dark variant

Date: 2026-12-03
Status: accepted (the user approved the design on 2026-12-03)

## Decision
Light (sand and ink) is the default. A dark variant (`data-theme="dark"` on `<html>`) gives
night in the bush: warm near-black, sand text, brighter terracotta. Apps follow the system
setting unless the user picks one.

## Why
Sunlight, plaster and clay read as light. "Clean" also reads best on a light field. Phones are
often in dark mode in the evening, so the dark variant is not optional.

## Affects
`tokens/tokens.css` (dark block), `docs/07-theming.md`.
