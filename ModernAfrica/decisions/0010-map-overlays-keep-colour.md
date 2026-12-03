# 0010. Map overlays keep their colours

Date: 2026-12-03
Status: accepted

## Decision
Lines, areas and markers drawn on a map, satellite image or 3D scene keep their own colours.
They are map content, like the imagery under them, not UI. Everything around the map
(panels, buttons, labels, legends' text) stays black and white.

## Why
Plain ink or white lines get lost on satellite imagery, and boundaries need to be told apart
at a glance. The user chose this over monochrome lines (solid, dashed, weight) and over
monochrome legend swatches only (which would no longer match the map).

## Affects
`docs/10-data-viz.md` (a "Maps" rule) and the black-and-white rule in `CLAUDE.md`.
No tokens changed: overlay colours belong to the app, not the guide.
