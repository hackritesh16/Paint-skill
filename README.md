# Paint Skill — AI Artist for Microsoft Paint

Teach a desktop-capable AI to draw natively in Windows Paint. The skill is model-agnostic: it needs an agent that can read instructions and inspect/control a Windows desktop. It does not supply an AI model, remote desktop connection, or autonomous vision API.

## Which brush should I use?

Open the [brush and color guide](references/brush-color.md) for Pencil and the nine brush styles, starting widths, opacity and overlap, Color Picker troubleshooting, and a mountain lake example with shadow, midtone and light colors. For a manual redraw, use the [two-layer workflow](references/reference-layer.md) directly in Paint. The scripts are optional.

**Ek drawing layer par rang ke upar rang lagao.** Sample karte waqt sirf reference dikhao. Paint karte waqt sirf artwork dikhao aur usi ko select karo.

## Faster native brushwork

**Ek jaise rang ko ek baar pick karo. Khuli jagah par bada brush lo, kinare par chhota aur bareek detail ke liye zoom karke 1 px Pencil chalao.** Finish one patch before switching colors. The [practical guide](references/fast-painting.md) covers brush size, safe color reuse, actual opacity trials, repairs and editable export.

Try “Paint this reference from top to bottom in MS Paint. Use a larger brush inside uniform areas and zoom in for individual edge pixels. Keep the original on a hidden layer. Use native tools only.”

This is a manual painting workflow. For exact matching across the entire target, keep faithful raster and combine only identical neighboring pixels in each row.

## Install
Clone or download this repository and register the folder as a local skill using your agent's documented skill installation method, or tell the agent to read SKILL.md and the linked references.

For the optional stroke runner, on Windows with Python 3.10+:
```powershell
python -m pip install -r requirements.txt
python scripts/paint.py validate examples/house.json
python scripts/paint.py calibrate
python scripts/paint.py draw examples/house.json
```
During the calibration countdown, point at the top-left and then bottom-right interior of the visible canvas. Select the requested brush/color in Paint before running each batch; switch back to Paint during the draw countdown. Run on the primary display, keep zoom and canvas fixed, and move the pointer to a screen corner to abort. Run screenshot output.png to capture the calibrated canvas locally. Recalibrate after any layout change.

## Example prompts
- Use Paint Skill to draw a realistic mountain landscape with textured foreground and soft sky.
- Draw a portrait from this reference using native pencil, airbrush and custom colors.
- Draw a labeled computer diagram with native shapes and text.

## Capabilities
The skill provides workflows for all visible brushes, palette/custom colors, width, shapes, text, fill, selection, crop, resize, rotation, layers and transparency, with version-aware discovery. Optional AI tools are opt-in. The helper executes validated canvas strokes, clicks and drags only; an agent must select toolbar controls and visually inspect the results. The agent may also execute everything via its native computer-use tools.

## Status
The manual method was used in Windows Paint for a layered landscape, including color picking, brushwork, zoomed Pencil marks and PNG export. The optional helper workflow and exact source fidelity were not validated in that study. Some features depend on Paint version, device, region, account and entitlement. No fixed toolbar coordinates; a screenshot-capable agent is required for autonomous tool selection.

## Draw from any supported reference image
Read [reference image workflow](references/reference-image.md). The optional `scripts/reference.py` extracts a custom palette and native stroke batches from a local Pillow-supported image (PNG, JPEG, WebP and more). The AI can reproduce the picture by selecting each color and executing strokes in Paint; no image import or paste is used as final artwork; a temporary reference layer is allowed. Artistic mode uses native brushes, shapes, shading and visual matching. Raster approximation has configurable resolution and palette limits. Live fidelity is not yet verified.


## Adaptive image redraw and repair
```powershell
python scripts/pipeline.py input.jpg job --quality balanced
python scripts/pipeline.py input.jpg detail-job --mode faithful --quality detail
python scripts/paint.py screenshot canvas.png
python scripts/repair.py job/reference-plan/target-preview.png canvas.png repair-job
python -m unittest discover -s tests -v
```
The pipeline reports a heuristic difficulty score, dominant RGB palette, recommended mode, native action count, canvas dimensions and complete native stroke batches. Draft, balanced and detail presets limit maximum side to 96, 256 and 512 pixels respectively. For faithful redraw, choose exact canvas dimensions and 100% zoom, select each batch color in Paint, and execute with the calibrated helper or desktop agent. Repair generates only mismatched-pixel strokes from an exact-size screenshot; artistic mode instead uses visual critique. This is not a one-click autonomous Windows controller; tool selection needs a desktop agent, and the native UI must be tested.

## Default: adaptive pixel raster
Two layers only (reference + drawing), eye-toggle sampling, top-to-bottom row completion, 1 px Pencil and short same-color runs (default 8 pixels). Use `python scripts/pipeline.py input.png job --mode faithful --quality detail --colors 0 --max-run 8` for RGB of the resized target, or `--max-run 1` for individual clicks. Exact RGB may produce many batches and be slow. Faithful raster remains the default for unspecified reference redraws. Requests for broad brushwork plus precise details use the native method above. Native UI selection and live testing are still required.
