# Theming

## Variants *(Proposed, decisions/0003)*

- **Light** (`:root`, default): sand field, ink text, terracotta-600.
- **Dark** (`:root[data-theme="dark"]`): night field, sand text, terracotta-400. Pattern colours do not change.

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
