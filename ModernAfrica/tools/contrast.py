"""WCAG contrast check for the ModernAfrica tokens.

Keep the values here in sync with tokens/tokens.css. Run: python tools/contrast.py
Surfaces are opaque in this guide (no glass), so there is nothing to composite except
the tinted soft fills.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from wcag import hex_rgb, over, ratio, table, separation  # noqa: E402  shared helpers in <repo>/tools/wcag.py

# ---------- Light (default, :root) ----------
print("LIGHT (default)")
L_BG = hex_rgb("#f4ede1")
L_SURFACE = hex_rgb("#fbf8f2")

l_surfaces = {
    "bg sand-100": L_BG,
    "surface sand-50": L_SURFACE,
    "sunken sand-200": hex_rgb("#ebe1cf"),
    "accent-soft/surf": over((164, 71, 43, 0.12), L_SURFACE),
    "danger-soft/surf": over((163, 23, 58, 0.10), L_SURFACE),
}

l_texts = {
    "text ink-900": hex_rgb("#221c18"),
    "muted ink-700": hex_rgb("#4d423a"),
    "dim ink-600": hex_rgb("#665a4f"),
    "accent-text t700": hex_rgb("#8a3920"),
    "terra-600 fill": hex_rgb("#a4472b"),
    "secondary indigo": hex_rgb("#2f4377"),
    "ok acacia-ink": hex_rgb("#3d6633"),
    "warning ochre-ink": hex_rgb("#7a5208"),
    "danger crimson": hex_rgb("#a3173a"),
    "info indigo-ink": hex_rgb("#2f4377"),
    "idle ink-500": hex_rgb("#867869"),
}
table(l_surfaces, l_texts)

print()
print("Text on the light fills:")
terra600 = hex_rgb("#a4472b")
sand50 = hex_rgb("#fbf8f2")
print(f"  sand-50 on terra-600    {ratio(sand50, terra600):6.2f}  (--color-on-accent)")
print(f"  sand-50 on terra-700    {ratio(sand50, hex_rgb('#8a3920')):6.2f}  (hover)")
print(f"  sand-50 on indigo-700   {ratio(sand50, hex_rgb('#2f4377')):6.2f}  (--color-on-secondary)")
print(f"  ink-900 on ochre-400    {ratio(hex_rgb('#221c18'), hex_rgb('#d9a23a')):6.2f}  (text on an ochre block)")
print(f"  sand-50 on crimson      {ratio(sand50, hex_rgb('#a3173a')):6.2f}  (danger button)")

print()
print("Separation (light): accent vs danger, accent vs warning, OK vs warning")
separation([
    (("terra-600", terra600), ("crimson", l_texts["danger crimson"])),
    (("terra-600", terra600), ("ochre-ink", l_texts["warning ochre-ink"])),
    (("acacia-ink", l_texts["ok acacia-ink"]), ("ochre-ink", l_texts["warning ochre-ink"])),
])

# ---------- Dark ([data-theme="dark"]) ----------
print()
print("DARK VARIANT")
D_BG = hex_rgb("#15120f")
D_SURFACE = hex_rgb("#201b17")

d_surfaces = {
    "bg night-950": D_BG,
    "surface night-900": D_SURFACE,
    "raised night-800": hex_rgb("#2a231e"),
    "accent-soft/surf": over((224, 122, 82, 0.16), D_SURFACE),
    "danger-soft/surf": over((255, 128, 149, 0.14), D_SURFACE),
}

d_texts = {
    "text sand-100": hex_rgb("#f4ede1"),
    "muted sand-400": hex_rgb("#c9baa6"),
    "dim sand-500": hex_rgb("#a39482"),
    "accent-text t300": hex_rgb("#eea283"),
    "terra-400 fill": hex_rgb("#e07a52"),
    "secondary ind-300": hex_rgb("#a7b6e6"),
    "ok acacia-300": hex_rgb("#a5cf8f"),
    "warning ochre-300": hex_rgb("#e7b955"),
    "danger crim-300": hex_rgb("#ff8095"),
    "info indigo-300": hex_rgb("#a7b6e6"),
    "idle sand-600": hex_rgb("#8a7c6c"),
}
table(d_surfaces, d_texts)

print()
print("Text on the dark fills:")
terra400 = hex_rgb("#e07a52")
print(f"  night-950 on terra-400  {ratio(D_BG, terra400):6.2f}  (--color-on-accent)")
print(f"  night-950 on terra-300  {ratio(D_BG, hex_rgb('#eea283')):6.2f}  (hover)")
print(f"  night-950 on indigo-300 {ratio(D_BG, hex_rgb('#a7b6e6')):6.2f}  (--color-on-secondary)")
print(f"  night-950 on crimson-300 {ratio(D_BG, hex_rgb('#ff8095')):5.2f}  (danger button)")

print()
print("Separation (dark): accent vs danger, accent vs warning, OK vs warning")
separation([
    (("terra-400", terra400), ("crimson-300", d_texts["danger crim-300"])),
    (("terra-400", terra400), ("ochre-300", d_texts["warning ochre-300"])),
    (("acacia-300", d_texts["ok acacia-300"]), ("ochre-300", d_texts["warning ochre-300"])),
])
