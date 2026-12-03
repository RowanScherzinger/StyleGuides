"""WCAG contrast check for the ModernAfrica tokens (black and white, decisions/0008).

Keep the values here in sync with tokens/tokens.css. Run: python tools/contrast.py
Surfaces are opaque, so only the soft tints need compositing.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from wcag import hex_rgb, over, ratio, table  # noqa: E402  shared helpers in <repo>/tools/wcag.py

# ---------- Light (default, :root) ----------
print("LIGHT (default)")
PAPER = hex_rgb("#ffffff")
STONE50 = hex_rgb("#f6f5f3")

l_surfaces = {
    "bg/surface paper": PAPER,
    "bg-alt stone-50": STONE50,
    "hover stone-100": hex_rgb("#eeece8"),
    "accent-soft/paper": over((17, 17, 17, 0.06), PAPER),
    "danger-soft/paper": over((179, 38, 30, 0.08), PAPER),
}
l_texts = {
    "text ink": hex_rgb("#111111"),
    "muted ink-700": hex_rgb("#474747"),
    "dim ink-600": hex_rgb("#616161"),
    "border stone-500": hex_rgb("#85827d"),
    "ok green-700": hex_rgb("#2e6a3c"),
    "warning amber-700": hex_rgb("#7a5600"),
    "danger red-700": hex_rgb("#b3261e"),
}
table(l_surfaces, l_texts)
print()
print("Text on fills (light):")
print(f"  paper on ink (primary button)   {ratio(PAPER, hex_rgb('#111111')):6.2f}")
print(f"  paper on ink-800 (hover)        {ratio(PAPER, hex_rgb('#2b2b2b')):6.2f}")
print(f"  paper on red-700 (danger)       {ratio(PAPER, hex_rgb('#b3261e')):6.2f}")

# ---------- Dark ([data-theme="dark"]) ----------
print()
print("DARK VARIANT")
N950 = hex_rgb("#0d0d0d")
N900 = hex_rgb("#161616")
d_surfaces = {
    "bg night-950": N950,
    "surface night-900": N900,
    "hover night-800": hex_rgb("#1f1f1f"),
    "accent-soft/surf": over((244, 244, 244, 0.08), N900),
    "danger-soft/surf": over((255, 138, 128, 0.12), N900),
}
d_texts = {
    "text fog-50": hex_rgb("#f4f4f4"),
    "muted fog-300": hex_rgb("#c4c4c4"),
    "dim fog-400": hex_rgb("#9e9e9e"),
    "border fog-500": hex_rgb("#767676"),
    "ok green-300": hex_rgb("#8fd19e"),
    "warning amber-300": hex_rgb("#f0c35a"),
    "danger red-300": hex_rgb("#ff8a80"),
}
table(d_surfaces, d_texts)
print()
print("Text on fills (dark):")
print(f"  night-950 on fog-50 (primary)   {ratio(N950, hex_rgb('#f4f4f4')):6.2f}")
print(f"  night-950 on red-300 (danger)   {ratio(N950, hex_rgb('#ff8a80')):6.2f}")
