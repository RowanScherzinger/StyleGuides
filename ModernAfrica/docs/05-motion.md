# Motion

Tokens: `--duration-fast` (120ms), `--duration-base` (200ms), `--duration-slow` (360ms),
`--ease-out`, `--ease-in-out`.

## Rules *(Proposed)*

- Hover and press: `--duration-fast` or `--duration-base` with `--ease-out`.
- Entering content: `.rise` (fade and rise 8px over `--duration-slow`). Stagger at most three items.
- Nothing bounces, spins or loops. Bands never animate.
- `prefers-reduced-motion` cuts every animation and transition to near zero (handled in the shared CSS).
