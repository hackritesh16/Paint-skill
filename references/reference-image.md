# Reference image to native Paint drawing

When a user supplies an image, default to recreating its visible composition, not inventing a different picture. Keep its aspect ratio and subject identity, placement, colors, important details and text. Inspect the reference before drawing. Do not copy, paste, or import reference pixels as final artwork. On supported Windows 11 Paint versions, an isolated temporary reference layer is allowed; follow [the reference layer workflow](reference-layer.md) and hide or remove it before final review.

## Choose a strategy

If the user requests native controls only, skip all scripts below. Follow the [layer loop](reference-layer.md) manually. For individual pixels use a full-opacity 1 px Pencil at a zoom that separates adjacent cells. For textured brushwork use the [brush and color guide](brush-color.md) and sample each patch locally.

For a request combining **wide brushes on flat areas and individual pixels in detailed areas**, follow [faster native brushwork](fast-painting.md). Treat it as artistic recreation with precise local corrections. Keep the original canvas size. If every output pixel must match, use faithful raster at the agreed dimensions. The optional planner resizes large images, so check the target size before using it.

1. Artistic recreation (optional): use the reference as a visual guide, map landmarks and silhouettes, extract a palette, plan contours and layers, fill broad areas, add shadows and highlights, then texture and detail. Choose native brushes/shapes according to the material. Compare reference and Paint screenshots after each pass.
2. Faithful adaptive raster (default): use the deterministic local stroke planner for photos, icons, logos, pixel art or complex images where placement matters more than artistic brush texture. It computes palette colors and horizontal pencil runs from the reference. It does not import an image into Paint. This method is limited by resolution, palette size, desktop latency and native Pencil behavior.

## Run deterministic mode
On Windows, install dependencies from requirements.txt. Run:
```powershell
python scripts/reference.py "C:\Pictures\reference.jpg" reference-plan --max-side 96 --colors 32
```
Read reference-plan/manifest.json. Open a new Paint canvas with exactly its width and height (pixels), white background, Pencil tool at 1 pixel, 100% zoom. Ensure the entire canvas is visible and exact pixel coordinates can be mapped. If this fails, use zoomed manual sections or report the limitation before relaxing a fidelity requirement. Calibrate the centers of the first and last pixels using scripts/paint.py calibrate; do not include borders, handles or toolbar. Recalibrate if layout or zoom changes. Use the manifest in order: choose the batch's RGB color using Paint's Edit colors dialog; verify the swatch, and run:
```powershell
python scripts/paint.py validate reference-plan/batch-000001.json
python scripts/paint.py draw reference-plan/batch-000001.json
```
Repeat for all batches, reusing the selected color when unchanged. The desktop-capable agent performs these steps, not the user, if it has the required controls. Compare a local canvas screenshot with target-preview.png, which is a comparison artifact only, never an input to Paint. Redraw incorrect areas with the correct color. Inspect the completed canvas and save only as requested.

Use a small initial target (96 pixels, 32 colors) for proof of operation. Increase to 256 or 512 pixels and up to 256 colors only when practical; the number of strokes can be very large. The preview is quantized, not the original. Transparent references are composited onto white in this mode; use artistic mode for transparent outputs. Animated files are processed as a still first frame. Text fidelity and photorealism are not guaranteed. If the desktop is inaccessible, explain that the plan cannot be executed there. 


## Adaptive planning and correction
When using helpers, use scripts/pipeline.py to generate job.json and a reference-plan even when artistic mode is selected. Review its difficulty estimate and actual action count before choosing the quality preset. After faithful execution, capture only the canvas at 100% zoom and use scripts/repair.py with the target-preview and exact-size screenshot. Select each repair batch's RGB in Paint and execute with Pencil. Inspect after each pass and stop if quality does not improve. The match fraction is against the quantized preview, not the full-resolution source.

The default scan completes one row at a time. Within a row, runs of identical RGB may be grouped by color; runs never cross a color boundary or exceed the configured pixel cap. Use --colors 0 for the resized target's RGB, or --max-run 1 for isolated pixel clicks. Keep only two layers and follow the eye-toggle workflow. Large exact-RGB jobs may be slow.
