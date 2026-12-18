# Paint Skill for Luna

Draw and paint directly in Microsoft Paint. Luna needs access to a Windows desktop, screenshots and pointer controls. The skill works with other desktop agents too. The guides can be used without Python.

## Start here

Download or clone this folder. Register it using the agent's local skill setup, or have the agent read [SKILL.md](SKILL.md) before starting. Keep the `references`, `examples` and `scripts` folders beside it.

**Try this prompt**

> Luna, Paint-skill ka SKILL.md padho. MS Paint mein shaam ke waqt apni poonch par soti hui narangi lomdi banao. Pehle pose aur badi shapes banao, phir roshni aur bareek detail lagao. Sirf Paint ke tools use karo. Aakhir mein poori drawing check karo.

| Goal | Where to start |
|---|---|
| Draw from words | [Sleeping fox in Hinglish](examples/sleeping-fox.md) · [House and color fills](examples/house-color.md) · [Subject recipes](references/art.md) |
| Choose colors, brushes and opacity | [Brush guide and mountain lake study](references/brush-color.md) · [Paint tools](references/tools.md) |
| Paint a reference with broad strokes and fine edges | [Fast brushwork](references/fast-painting.md) · [Layer and Color Picker sequence](references/reference-layer.md) |
| Reproduce specific pixels or fix mismatches | [Reference planner, Luna instructions and repair](references/reference-image.md) |

**Same rang ki khuli jagah par bada brush, kinare par chhota brush aur zoom karke 1 px Pencil.** For exact redraws the default is one row at a time with 1 px Pencil. Preserve the requested size, colors and method. If a reference is used in layered Paint, sample with only the source visible, then hide it and select the visible artwork before drawing. Never use an imported preview as the finished drawing.

## Optional Windows runner

Use Python 3.10+ from the repository root. Skip the helpers for manual-only requests. Planning and tests need Pillow. The mouse runner additionally needs PyAutoGUI and a visible Windows Paint window on the primary display.

```powershell
python -m pip install -r requirements.txt
python scripts/paint.py validate examples/house.json
```

For the house example, open a fresh blank canvas and make sure it is fully visible. Select a black Pencil or solid Brush. Run each command separately.

1. Run `python scripts/paint.py calibrate`. During the two countdowns point at the centers of the first and last canvas pixels, top left then bottom right. Exclude borders and handles.
2. Run `python scripts/paint.py draw examples/house.json` and switch back to Paint during the countdown. Verify the outline, then follow [the fill guide](examples/house-color.md).
3. Recalibrate after any change to the view or window. Move the pointer to a screen corner to abort. If interrupted, inspect the canvas before resuming.

The runner checks the Paint window, focus, bounds and cursor during drawing. The agent must verify the document, active layer, visible canvas, selected controls and actual marks. No fixed toolbar positions or Luna-specific API are required.

## Get the next Paint actions

If the requested reference fits within **512 × 512** and white compositing is appropriate, try this local example. Use a new output directory. Replace `input.png` with the authorized source.

```powershell
python scripts/pipeline.py input.png job --quality detail --colors 0 --compact
python scripts/luna.py job/reference-plan/manifest.json --batch 1 --count 4
```

The second command shows up to four batches with the tool, RGB, hex and **canvas pixel coordinates**. It sends no mouse input. Luna can follow them with native desktop controls. To run a single inspected batch on a calibrated 1:1 canvas use [the execution instructions](references/reference-image.md#read-and-run-a-batch). Only an explicit `--draw` sends input from `luna.py`.

- `--compact` keeps actions inside one manifest and avoids writing a file for every color batch. Omit it for individual JSON files.
- `--min-block 4` optionally uses filled rectangles for solid areas at least 4 × 4 target pixels. Run the [rectangle checks](references/reference-image.md#optional-solid-rectangles) first. Keep it off for strict row order.
- `--colors 0` keeps RGB **after** resizing and white compositing. Large sources are scaled down. Never silently substitute a smaller job for a full-size request.

## What has been checked

The [96 × 96 test](tests/test_luna.py) uses flat colors and a one-pixel diagonal. Both plans reconstruct all 9,216 target pixels exactly once in a simulation.

| Plan for the same target | Drawing actions | Batches |
|---|---:|---:|
| Pencil, run cap 8 | 1,242 | 196 |
| Pencil plus `--min-block 4` | 84 | 73 |

This counts planned clicks, strokes and shape drags. It excludes tool selection, color changes, shape commits and review. Photos with few identical colors may see little benefit. The earlier [mountain lake study](references/fast-painting.md) used Paint manually. The new runner and rectangle edges still need live Windows testing. Luna's actual speed depends on desktop latency and the artwork.

Run the offline checks with `python -m unittest discover -s tests -v`.
