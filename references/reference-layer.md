# Temporary reference layer (Windows 11 Paint)

Use this workflow for reference-guided native drawing when layers are available. The imported source is a temporary visual aid, never the final output.

For an existing project, identify the source and drawing by their thumbnails and reuse them. Preserve existing work. Layer numbers can change. A painting pass is another application of color on the same drawing layer. See the [brush and color guide](brush-color.md) for examples. When working manually, skip script-based extraction.

If the reference and drawing are already in place, start at step 3.

1. For a new drawing, preserve existing documents and create a fresh document with suitable dimensions. Open Layers and use the initial empty image layer above the background as the reference. Select it. Use File > Import to canvas > From a file if shown, or paste the authorized image from the clipboard. Commit the placement and verify the thumbnail and image alignment. If importing changes canvas dimensions, recalibrate.
2. If one does not already exist, create a separate transparent drawing layer above the reference. Use only this single drawing layer plus the reference layer; add more layers only when explicitly requested. Never draw on, merge with, or flatten the reference layer. Keep its identity by thumbnail, or name it Reference if layer naming is available.
3. Check visibility and selection independently. An eye button labeled “Show layer” may describe the next action, meaning the layer is hidden. Confirm against the canvas. A selected lower layer can still be obscured by visible artwork above it. For individual pixels, zoom until neighboring pixels are separately addressable. Recalibrate after a view change.
4. Mandatory eye-toggle drawing loop, for every color/region:
   - Hide the artwork first. Show the reference and select its row. Verify the source alone is visible above the background. Keep canvas zoom and placement unchanged.
   - Inspect the region, remember its normalized canvas coordinates and boundaries, and sample the intended color with the eyedropper (or use exact local RGB extraction).
   - Click the reference layer's eye button to hide it. Show the drawing layer and select its row. Check for a hidden active layer warning. Verify the artwork alone is visible above the background, the sampled color is still active, and the tool, width and opacity are correct.
   - Paint that same region at its recorded canvas coordinates with the appropriate native brush, shape, pencil or fill. Never draw while the reference is visible or selected. For faithful raster work use a 1 px Pencil, isolated clicks or short identical-color runs of at most 8 pixels by default. Finish the current row before moving down; do not group strokes across rows. For requested brushwork, build up each patch with short strokes before moving down.
   - Inspect the independent artwork. Repeat show–sample–hide–paint for the next region, including shadows, highlights and textures. For comparison, hide the artwork and show the reference; restore artwork and hide reference again before drawing. Never merge source and artwork.
   - If visibility controls are unavailable or sampling changes unexpectedly, keep the reference separate. Use a separate source window and Edit colors when working manually, or local RGB extraction when allowed. Reobserve and recalibrate if canvas geometry changes.
5. Before final review, hide the reference. Verify that the artwork alone covers the intended areas and no source pixels remain visible. If removal is requested, delete only the temporary reference layer after review; preserve all artwork layers and user content. If the layer cannot be deleted, keep it hidden and export only the independent visible artwork. Do not save an editable project with a hidden reference unless the user wants it retained. Check again before export. If available, Save as project (.paint) can preserve artwork layers; PNG is useful for flattened output.
6. If Paint lacks layers, keep the source in a separate window or use the existing RGB extraction workflow. Never paste the source as the final artwork.

References: https://blogs.windows.com/windows-insider/2023/09/18/paint-app-update-adding-support-for-layers-and-transparency-begins-rolling-out-to-windows-insiders/ ; https://www.windowscentral.com/software-apps/windows-11/i-switched-from-photoshop-to-microsoft-paint-for-these-image-editing-tools-on-windows-11 ; https://blogs.windows.com/windowsexperience/2025/10/16/new-experiences-currently-rolling-out-for-windows-11/
Live eyedropper and import behavior must be tested on the installed Paint version.

## Two-layer raster default
Scan from top to bottom; within each row inspect left to right. Sample each pixel's RGB, hide the reference using the eye icon, and paint the corresponding pixels on the one drawing layer. Adjacent identical colors may share short runs. Reuse colors only within the current row. Check alignment and finished rows before continuing. For source-file RGB use scripts/pipeline.py with --colors 0 (resized RGB) or a smaller quantized palette for speed. Never draw long strokes over changing colors.
