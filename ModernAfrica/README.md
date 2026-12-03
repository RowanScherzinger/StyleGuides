# ModernAfrica Style Guide

Modern, clean and African, in black and white. Ink on white paper, a classic serif for
headings, small tracked capitals for labels, hairlines instead of boxes, and one thin band of
geometric pattern (triangles, blocks, lattice, chevrons) at the edge of a page, the way a
painted border frames a plain wall. Light by default, with an inverted dark variant.

Open `examples/preview.html` in a browser to see it. The button at the top right switches day and night.

## Who uses it

The Nyathi dashboard and calendar (static web pages).

## Layout

```
README.md          you are here
CLAUDE.md          rules for an agent editing or applying this guide
tokens/
  tokens.css       every value: colour, type, space, shape, shadow, motion
css/
  modernafrica.css shared classes: .band, .tile, .card, .btn, .chip, .input, .divider, .motif, .glyph
examples/
  preview.html     a live sample of the tokens and components
tools/
  contrast.py      WCAG contrast check for both variants, plus hue separation of the status colours
                   (uses the shared helpers in the repo's root tools/wcag.py)
docs/
  00-principles.md       the feel, do/don't
  01-color.md            palette, roles, status, measured contrast
  02-typography.md       typefaces, scale, rules
  03-spacing-layout.md   4px scale, composition, breakpoints
  04-components.md       tiles, cards, buttons, chips, inputs, dividers
  05-motion.md           tokens and the motion budget
  06-iconography.md      pattern bands, motifs, status glyphs
  07-theming.md          light default, dark variant, switching
  08-accessibility.md    contrast, focus, motion, colour blindness
  09-voice-and-copy.md   tone and wording
  10-data-viz.md         series order
decisions/
  NNNN-*.md        one file per decision, with the reason (accepted / proposed)
```

## How to use it from another project

Add this to the consuming project's `CLAUDE.md` or `README.md`:

```markdown
## Visual style
Follow the style guide at `<path to StyleGuides clone>/ModernAfrica` (read its CLAUDE.md first).
Copy `tokens/tokens.css` and `css/modernafrica.css` into the app; never hardcode a colour, size or duration.
```

Nothing is loaded from a CDN: no webfonts, no images. Patterns are CSS gradients and icons are
inline SVG masks, so the guide works under a `default-src 'self'` Content-Security-Policy.
