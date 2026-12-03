# 0007. Flat opaque surfaces

Date: 2026-12-03
Status: superseded by 0009

## Decision
Cards are opaque with a hairline border, medium radius (14px) and a soft shadow. No glass,
blur, gradients or grain.

## Why
"Clean" and "modern": flat surfaces let the pattern bands carry the character. Opaque
surfaces also make contrast exact, with no compositing to worry about.

## Affects
`--radius-*` and `--shadow-*` tokens, `.card` and `.tile`, `docs/04-components.md`.
