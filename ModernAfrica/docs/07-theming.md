# Theming

## Variants *(Proposed, decisions/0003)*

- **Light** (`:root`, default): ink on white paper.
- **Dark** (`:root[data-theme="dark"]`): fog-white on near-black. Bands invert.

## Switching

Follow the system unless the user has chosen. Put this in `<head>` before the CSS paints, so
there is no flash:

```html
<script>
  const saved = localStorage.getItem("ma-theme");
  const dark = saved ? saved === "dark" : matchMedia("(prefers-color-scheme: dark)").matches;
  if (dark) document.documentElement.dataset.theme = "dark";
</script>
```

A toggle writes `"light"` or `"dark"` to `localStorage["ma-theme"]`. Apps on the same origin
share the choice through that key.

## Forced dark mode

The light variant declares `color-scheme: light dark` on the root (and pages add
`<meta name="color-scheme" content="light dark">`). A page that says it is light-only gets
darkened by browsers with a forced dark mode, such as Chrome's auto-dark, and the light
variant turns muddy. Form controls set their own `color-scheme` so native pickers still match
the variant.
