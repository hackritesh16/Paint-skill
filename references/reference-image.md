# Redraw a reference in Paint

Inspect the authorized picture. Preserve its aspect ratio, placement, subject, text and important edges. Follow the [two-layer sequence](reference-layer.md) for sampling and comparison. If layers are unavailable, keep the source in a separate window. The artwork must stand on its own with the source hidden.

## Choose the method

- **Manual only** means no helper scripts, including extraction. Pick the source color in Paint, hide the reference and select the visible drawing before making each group of marks. Follow the requested method below.
- **Faithful rows** are the default for a supplied picture. Inspect each row left to right, top to bottom. Use full-opacity 1 px Pencil. Within a row reuse RGB for disjoint marks, lifting between them. Stop a run at a different RGB, the row end or the run limit. Do not group a color across the entire picture. Zoom until adjacent pixels are addressable.
- **Brush painting** uses [local color and texture](brush-color.md). Map landmarks, block silhouettes, then paint shadows, light and texture. For “bada brush aur pixel detailing”, [finish one patch at a time](fast-painting.md). Check against the same region of the source. Describe this as an artistic match.
- **Solid rectangles** are optional for flat designs where the chosen method permits spanning rows. Test the tool first. Exact pixel placement must be verified on the actual Paint version.

## Plan locally when helpers are allowed

Start with the [setup](../README.md#optional-windows-runner). Use a new directory each time. To examine the source without creating a stroke plan, run `python scripts/analyze.py input.png`. It estimates edge density and palette. It cannot tell whether a face, small text or a key landmark looks right.

```powershell
python scripts/pipeline.py input.png job --quality detail --colors 0 --max-run 8 --compact
```

Read `job/job.json`. Check source dimensions against `canvas`, then inspect `native_actions`, `batches`, the manifest and comparison preview. The preview is for local checks only. Never paste it into Paint. The planner handles Pillow-supported images, applies EXIF orientation, processes the first frame and composites transparency onto white. For transparent output, use a manual workflow that preserves alpha.

| Setting | Effect |
|---|---|
| `--quality draft`, `balanced` (default), `detail` | Maximum side and palette are 96 px / 32 colors, 256 px / 96 colors and 512 px / 256 colors respectively. Smaller sources stay at their original dimensions. |
| `--max-side 8` through `512` | Overrides the longest-side limit. A larger original will be resampled. Use manual sections if the original size exceeds the planner and must be preserved. |
| `--colors 0` | Keeps RGB of the white-composited target at the planned dimensions. Values 2–256 reduce the palette. Verify the user accepts any loss. |
| `--mode auto` or `faithful` | Plans the default raster. `--mode artistic` adds the same raster as a fallback. The agent does the brushwork. |
| `--max-run 1` through `32` | Caps adjacent identical Pencil pixels, default 8. For clicks only, use 1 with block fill off. |
| `--compact` | Embeds each batch's `plan` in the manifest. Otherwise each batch references a neighboring JSON `file`. Both work with Luna. |

For a plan without job analysis, `python scripts/reference.py input.png reference-plan --max-side 512 --colors 0 --compact` writes `reference-plan/manifest.json` and its preview. Use the same execution procedure.

## Read and run a batch

1. Open a fresh Paint canvas of exactly the planned width and height with a white background, or verify the existing matching document. Preserve the reference layer alignment. If target size differs from the source, use the agreed target coordinates and RGB map. Do not sample mismatched screen positions.
2. Preview a small window of instructions. Batch numbers start at **1**. `--count` previews 1–32 consecutive batches. Start with four.

   ```powershell
   python scripts/luna.py job/reference-plan/manifest.json --batch 1 --count 4
   ```

3. Read `tool`, `settings`, `rgb`, `hex` and `actions_px`. Each point is a **zero-based canvas pixel**, with both endpoints included. For example, a stroke from `[4,2]` to `[11,2]` paints eight cells in the third row. For native desktop controls, map these points to the [current visible canvas](../SKILL.md#2-locate-the-canvas-and-plan-a-pass). Never use them directly as absolute screen positions.
4. Verify the intended source patch and color, hide the source, then show and select the drawing. Set the actual tool and swatch in Paint. For Pencil use 1 px and full opacity. Follow the actions in order with desktop controls. Inspect the first mark and each completed batch. Review upcoming steps together to reduce repeated lookups.
5. **Optional runner for one inspected batch.** Use the primary display at true 1:1 with the entire canvas visible. Calibrate with `python scripts/paint.py calibrate`. Set the controls first. Run the following command **only if that batch still needs drawing**. Switch to Paint during the five-second countdown.

   ```powershell
   python scripts/luna.py job/reference-plan/manifest.json --batch 1 --draw
   ```

   This validates one plan and checks the calibrated size before sending mouse input. A matching size cannot prove the origin, zoom or layer is correct. Each invocation loads the manifest and waits for focus. A photo with thousands of unique colors can still take many hours. Prefer direct desktop controls for short marks if available.
6. Verify the actual result. Record the last good batch and any partial marks before a pause. Resume with `--batch N` at the first unfinished batch. If some marks already landed, inspect its `actions_px` and finish only the missing ones manually. There is no automatic checkpoint or replay.

## Optional solid rectangles

```powershell
python scripts/pipeline.py input.png blocks --quality detail --colors 0 --min-block 4 --compact
python scripts/luna.py blocks/reference-plan/manifest.json --batch 1
```

`--min-block N` accepts 2–64, or 0 for off. It finds areas of identical **target RGB** at least N pixels in both dimensions. Every rectangle is one batch. Remaining cells use short Pencil runs. Batches follow the top row of each action. A rectangle covers part of later rows. Keep this off for strict row-by-row or individual-click work. When the palette has been reduced, distinct source colors may now share a target RGB.

- First test a small known rectangle on a separate disposable canvas. Select Rectangle, **No outline**, **Solid color**. Check which swatch provides the fill. Some versions use Color 2. Set both colors to the target if needed, then restore the intended Color 1 for Pencil.
- Use the indicated upper-left and lower-right pixel centers. Commit the shape using the installed Paint controls and inspect all four edges, corners and adjacent cells. Look for a missing last column, an extra row, a border or a live selection. Never start another drag while resize handles are active.
- If the test fails, keep the Pencil plan. For a failure during work, safely undo the bad shape and repair just the missing area. Do not replay the entire image over completed work. Recalibrate after switching documents or views.

## Inspect and repair

With the source hidden and artwork selected, dismiss selections, move the cursor off the artwork, hide any grid and verify a clean 1:1 view. Recalibrate if needed. Use a fresh screenshot filename and repair directory.

```powershell
python scripts/paint.py screenshot canvas.png
python scripts/repair.py job/reference-plan/target-preview.png canvas.png corrections --max-run 8 --compact
python scripts/luna.py corrections/manifest.json
```

The screenshot must match the planned dimensions exactly. If much of the picture is shifted or tinted, check alignment, display scaling, source visibility and color settings before making repairs. The comparison is against the **planned target**. A perfect score on a reduced palette or scaled canvas cannot establish an original-size match.

Repair visits only mismatched pixels in row order using Pencil. A pixel is flagged if any channel differs by more than `--tolerance` (default 0). An empty `steps` list means no repairs are scheduled. Inspect and repeat the comparison after corrections. Stop if the result fails to improve. For textured painting use visual comparison at fit and detail zoom to preserve intentional brush marks. Export only as requested, with the source hidden.
