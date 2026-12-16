# Multicolor house demonstration

Use a fresh white canvas. Calibrate the interior and select a black pencil or solid brush with modest width. Run house.json and verify the outline is closed. Then choose the Fill tool and set each custom RGB color in Paint using the actual dialog. Use the normalized canvas positions below; inspect after every fill.

| Area | RGB | Canvas point |
|---|---|---|
| Roof | 170, 66, 48 | 0.50, 0.30 |
| Walls | 247, 213, 156 | 0.40, 0.68 |
| Door | 115, 78, 52 | 0.49, 0.64 |
| Windows | 128, 200, 237 | 0.33, 0.54 and 0.67, 0.54 |
| Sky | 212, 235, 255 | 0.10, 0.10 |

If fill leaks, undo and close the gap using the original outline color. Add highlights or texture with an available brush. For each single click the optional helper accepts a JSON plan such as {"actions":[{"op":"click","points":[[0.50,0.30]]}]}. Select the correct color and Fill tool before each execution. This example uses native Paint features rather than image import.
