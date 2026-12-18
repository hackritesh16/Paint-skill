# Multicolor house in native Paint

Use a fresh white canvas. Coordinates are fractions from the top left. For example, `(0.50,0.30)` means halfway across and 30% down the canvas. Keep the whole drawing visible for the outline.

## Draw the outline

Use a black Pencil or solid Brush with modest width. For manual work follow these paths in Paint. Lift between paths. The native Rectangle tool also works for the walls and windows with no fill.

1. **Walls and roof.** Trace `(0.20,0.80) → (0.20,0.40) → (0.50,0.15) → (0.80,0.40) → (0.80,0.80) → (0.20,0.80)`. Join the two roof corners horizontally at `y=0.40`.
2. **Door.** Draw `(0.43,0.80) → (0.43,0.57) → (0.57,0.57) → (0.57,0.80)`. Put a small knob at `(0.55,0.69)`.
3. **Windows.** Draw two closed rectangles. The left spans `(0.28,0.49)–(0.38,0.60)`. The right spans `(0.62,0.49)–(0.72,0.60)`.

If scripts are allowed, [house.json](house.json) contains these same outlines and knob. Use the [calibrated runner](../README.md#optional-windows-runner) once instead of drawing the paths manually.

## Fill from the inside

First check the roof corners, door base and window seams at detail zoom. Then choose Fill, verify each custom RGB in Paint and click well inside each area. Inspect after each click. Both windows share one swatch.

| Area | RGB | Canvas point |
|---|---|---|
| Roof | 170, 66, 48 | 0.50, 0.30 |
| Walls | 247, 213, 156 | 0.40, 0.68 |
| Door | 115, 78, 52 | 0.49, 0.64 |
| Windows | 128, 200, 237 | 0.33, 0.54 and 0.67, 0.54 |
| Sky | 212, 235, 255 | 0.10, 0.10 |

If a fill leaks, undo only that fill and close the gap in the outline color. Zoom back out and make sure the roof and walls read as separate surfaces. For afternoon light, try a thin darker band under the roof and a short pale reflection near the upper left of each window.
