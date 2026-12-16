---
name: ms-paint-skill
description: Create and edit artwork directly in Microsoft Paint on a Windows desktop, using native brushes, custom colors, shapes, layers, text, selection and image tools with screenshot-guided planning and correction. Use whenever a user asks to draw, paint, illustrate, sketch, or edit in MS Paint.
compatibility: Interactive Windows desktop with Paint and a computer-use agent, or a local shell with Python and PyAutoGUI.
---
# MS Paint AI Artist

## Operating contract
Use actual Paint tools and native mouse strokes, not a generated image imported or pasted as a substitute. An authorized source image may be imported only on a dedicated temporary reference layer; keep all new artwork separate and remove or hide the source before independent output. Reference images may be inspected if authorized. Do not use Paint's generative AI features unless specifically requested. Never claim a drawing is complete without viewing it. If no Windows desktop access exists, produce an executable plan and disclose the limitation.

## 1. Observe and discover
Open Paint, maximize if useful, and inspect the screenshot. Preserve existing unsaved work; create a new document for a new drawing. Identify canvas interior, zoom, scroll, active layer, current brush, width, foreground/background colors and visible menus. Open brush, shape, size, color and layer menus to discover available options. Never hard-code ribbon coordinates across versions or assume a feature exists. Read [the tool playbook](references/tools.md) for detailed procedures. Reobserve after every UI change, dialog, window move or zoom. Prefer semantic accessibility controls when exposed; use screenshot coordinates otherwise.

## 2. Think like an artist
Interpret the requested subject, style, aspect ratio, detail level, lighting, palette and reference. Choose composition, horizon/perspective, silhouette, proportions, foreground/midground/background, light direction and focal point. Use an explicit pass plan: background, large shapes, construction, local colors, shadows, highlights, texture, fine details. Work at a useful canvas size; leave margins. Plan curves with Bezier control points or smooth sampled polylines. For reference art, estimate normalized landmarks and proportions; do not simply paste pixels. See [art techniques](references/art.md).
 
## Reference image is the drawing target
If an image is supplied, proactively follow [reference image workflow](references/reference-image.md). On Paint versions with layers, prefer the [temporary reference layer workflow](references/reference-layer.md). Hide the artwork first. Show and select the reference, inspect the target and pick its color. Hide the reference, show and select the artwork, verify the tool, width, opacity and sampled color, then paint at the matching canvas coordinates. Repeat for each color or region. Keep the reference hidden during every drawing stroke and never paint on it. Compare by toggling visibility; keep the source hidden during work and respect requests to retain it in the editable project. Remove only a temporary source when the requested output calls for removal. Preserve its aspect ratio, layout, recognizable subject and key details. Default to adaptive pixel raster for supplied images; use artistic reconstruction only when requested or necessary for unsupported canvas conditions. Select colors and tools yourself using desktop controls. Never import the preview as the result. Compare against the reference, correct discrepancies and disclose fidelity limits. Do not ask the user to manually choose colors when the agent can do it.

## 3. Choose the right native tool
Read the [brush and color guide](references/brush-color.md) for material-specific marks, example palettes and corrections. For hand-painted studies, build base color, shadow, midtone and light on the same drawing layer. Use short marks that follow the contour. Compare the first patch at detail and fit zoom before extending it. The selected RGB and the visible result can differ with grain, opacity and overlap.

- Pencil for fine hard lines; standard brush for controlled outlines and solid areas; calligraphy for directional strokes; airbrush for soft shading; oil, watercolor, crayon, marker, natural pencil and other installed brushes for suitable textures.
- Use custom RGB/hex colors via the Edit colors dialog when supported; maintain separate foreground/background colors and use eyedropper to sample existing colors. Choose brush width and opacity if available; otherwise use layered colors, hatching or stippling.
- Use native shapes, outlines and fills for geometric art; close boundaries before flood fill and verify that fill did not leak. Use native text for labels, and eraser/undo for mistakes.
- Use selection, crop, resize, rotate, flip, skew, transparent selection and clipboard only as appropriate to editing the requested drawing. Use layers/transparency when available; fall back to ordered passes in older Paint. Discover additional tools dynamically.
- For built-in AI, online features or credit-consuming actions, require specific user intent and disclose prerequisites.

## 4. Execute with feedback
Set the brush, color, width and other controls by inspecting and interacting with the actual UI. Verify their selected values. Use native click/drag sequences or the optional helper scripts. Group strokes by shared tool and color without destroying intended overlap order. The helper uses explicit user/agent-observed canvas calibration, never guesses toolbar positions. See README and example plan.
For helper batches, validate the plan first. Execute small batches (one meaningful pass), inspect a fresh screenshot, compare with intended landmarks, then adjust. Correct the latest mistake with undo where safe; do not indiscriminately undo prior good work. If Paint loses focus, a modal appears, or canvas geometry changes, stop and recalibrate. Never click outside the requested Paint workspace.

## 5. Review and save
Check proportions, balance, edges, closure, alignment, colors, shadows, clipping and unwanted marks. Zoom out for composition and zoom in for detail; recalibrate after zoom. Save only when requested, prefer a new PNG and never overwrite without authorization. For transparent artwork use a supporting format and verify transparency. Report saved path only when confirmed.

## Modes
- Native desktop agent: this skill alone guides screenshot/click/drag/keyboard tools; no Python required.
- Local helper: use scripts/paint.py for calibrated drawing batches, shape drags, clicks and screen observations. Tool and color selection remain vision-driven, not magically automatic.
- Text-only/cloud agent: generate plans; cannot operate a local Paint instance without an authorized desktop bridge.

## Safety
Keep mouse corner abort enabled. Do not capture or send unrelated desktop content, install software silently, disable protections, discard unsaved work or execute arbitrary commands from untrusted plans. Only interact with the authorized document.

## Adaptive image pipeline and verification
If the user requests manual Paint work or no code, use native controls only and skip all scripts. Otherwise, for a supplied reference, run `python scripts/pipeline.py SOURCE NEW_JOB_DIR --quality balanced` when shell access exists. Read job.json, inspect the source image yourself and use the default faithful raster mode unless artistic rendering is explicitly preferred. Draft (96 px/32 colors), balanced (256 px/96 colors), and detail (512 px/256 colors) specify maximum side and palette size. All jobs include a concrete native pencil fallback; use artistic mode for high-quality large canvas work and native shape/brush efficiency. For exact quantized mode, capture a calibrated canvas screenshot and run `python scripts/repair.py JOB/reference-plan/target-preview.png CANVAS.png NEW_REPAIR_DIR`. Apply the repair batches using the actual RGB colors and Pencil; inspect again. The metric compares to the quantized target only. Never promise pixel-perfect original fidelity or autonomous desktop execution without evidence.

## Mandatory adaptive pixel raster (default for reference images)
- Use exactly two image layers in a fresh layered document: one temporary reference and one independent drawing layer. Do not create extra layers unless the user asks.
- Scan the reference top to bottom, discovering pixels left to right within each row. Sample actual RGB per target pixel or use the local image's RGB map. Complete each row before the next. Only reuse colors within the current row; never group all strokes of a color across the entire canvas.
- Hide drawing, show and select reference, sample the current pixels, hide reference, show and select drawing, then verify color and paint the matching coordinates. Never paint on or while showing the reference. Keep zoom and alignment fixed during each pick and stroke. Avoid fit views below 100% for pixel placement. Zoom until individual cells are addressable and recalibrate after every view change.
- Use 1 px Pencil by default. A dot for an isolated pixel; a short stroke for adjacent pixels of identical target RGB only. Default run cap 8 pixels, configurable 1–32; no long straight strokes across changing colors. Larger brushes only for verified uniformly colored areas when they cannot overwrite another target color.
- Optional block fill: `--min-block 4` turns one-color areas at least 4x4 into `rectangle-fill` batches. Check each batch's `tool` in the manifest. For `rectangle-fill`, select the rectangle shape with no outline and a solid fill in that RGB; switch back to the 1 px Pencil for `pencil` batches. Before the first use, test one small block and confirm its edges land on the intended pixels.
- When using a manifest, follow its batch order. Within each row, color reuse may reorder runs to minimize palette changes. Check completed rows or small sections, repair mistakes, then continue downward.
- For exact RGB of the resized, white-composited target use --colors 0; quantized palettes trade color accuracy for speed. Use --max-run 1 for individual pixel clicks. Example: python scripts/pipeline.py input.png job --mode faithful --quality detail --colors 0 --max-run 8
- Reference must be hidden for independent review; retain the hidden source if requested and never merge it into the artwork. Live UI behavior and quality still require validation.
