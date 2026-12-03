# Data viz *(Proposed)*

No colour, so series are told apart by fill. In order:

1. Solid ink (`--color-text`)
2. Outline: transparent with a 1.5px ink border
3. Hatched: `repeating-linear-gradient(45deg, ink 0 2px, transparent 2px 5px)`
4. Solid grey (`--color-border-strong`)

- Always show a legend, and label values where there is room.
- Gridlines in `--color-border`, labels in `--color-text-muted`, numbers tabular.
- Never use a status colour for a series.
- In calendars, an event's category is a small square in its fill beside the title.

## Maps (decisions/0010)

Lines, areas and markers drawn on a map, satellite image or 3D scene keep their own colours:
they are map content, not UI. Pick colours that stand out on the imagery, and add
dashes or weight as well, so they don't rely on colour alone.

- The legend swatches match the map colours. Give a white or pale swatch a dark halo so it
  shows on paper.
- Labels floating on the map are white with a dark halo in both variants.
- Everything around the map (panels, buttons, text) stays black and white.
