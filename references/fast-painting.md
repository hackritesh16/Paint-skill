# Faster painting from a reference in MS Paint

**Jahan rang ek jaisa hai, wahan ek baar rang uthao aur utna hi bada brush lo jitna andar sama sake. Rang badle to dobara pick karo. Kinare, patte aur chamak ko zoom karke 1 px Pencil se banao.**

Use this method for native brushwork with close visual matching, including requests to paint broad areas quickly and work pixel by pixel on details. It uses the same two layers as the [reference workflow](reference-layer.md). No drawing script or new layer is needed. For an exact RGB copy throughout, use [faithful raster](reference-image.md) from the start.

## Reduce the number of tool changes

1. **Map the scene at fit view.** Compare the source alone and artwork alone. Mark the positions of the highest point, horizon, main silhouettes and shoreline in canvas coordinates. When resuming, identify the first visible difference worth fixing and leave correct areas alone.
2. **Work from the top down in small overlapping views.** Pick one continuous surface such as the sky between a peak and a cloud. Keep the view still while sampling and painting. For manual work, compare the center, ends and narrowest part of a candidate patch. If the shade drifts, split it. A few spot checks only establish visual similarity.
3. **Pick once for a matching patch.** Hide the drawing, show and select the reference, then pick the local color. Hide the reference, show and select the drawing and verify Color 1, tool, size and opacity. Try one mark. If it matches, finish the adjacent same-tone marks with the same settings while the drawing stays visible. Pick again at the next shade, material or light change. Keep shadow, midtone and highlights in their intended order.
4. **Stop the broad brush short of edges.** Allow room for the full brush radius, rounded ends and any spray. Shrink the brush where the patch narrows. Use short overlapping curves and dabs that turn with the surface. Keep holes between branches and thin slivers of sky clear. For a solid, closed, uniform shape, Fill can save strokes after checking the boundary on the drawing alone. Undo immediately if color escapes. Skip Fill on textured or open areas.
5. **Complete details in the same view.** Use a smaller brush for local texture. Switch to full-opacity 1 px Pencil for exact single dots or short runs. Zoom until individual cells are distinguishable. Check neighboring cells before crossing a boundary. Sample the edge separately. Finish this section before panning, recording the last landmark and any unfinished edge.
6. **Check a batch, then repair just the mismatch.** Compare shape and brightness at fit view and edges at detail zoom. Check an early test patch before repeating a stroke pattern. Keep the reference hidden for independent review. Recheck the canvas origin after switching views.

### Decide where to spend time

| What you see | Fast native action | Stop or change tools when |
|---|---|---|
| Solid sky patch inside a silhouette | Use the widest safe ordinary Brush and cover the interior with a few overlapping dabs | A cloud edge, branch, gradient or narrow gap enters the footprint |
| Gradual light change | Pick neighboring shades, bridge with a sampled intermediate tone and light Watercolor passes | The overlap gets muddy or forms bands |
| Broken texture | Group a few short Crayon or Oil marks on one plane, varying lengths and gaps | The pattern starts looking stamped |
| Tiny high-contrast detail | Zoom in and use the separate Pencil tool for individual pixels | The next cell changes color or crosses an edge |
| Exact RGB throughout | Follow the current row using 1 px Pencil and verified identical runs | Any RGB changes, the run cap is reached or the row ends |

For example, 24 adjacent pixels of the **same verified RGB** in one row need three 8-pixel Pencil strokes at the default cap, to cover all 24 pixels. This counts drawing actions only. If each pixel differs, there is no such saving. A textured brush can change even the center color. Never claim a time multiplier or exact fidelity based on brush size.

## Lessons from a mountain lake study

These are starting points observed on a 1632 × 964 painting. Opacity percentages refer to the displayed setting where available. Slider positions, brush footprints and zoom depend on the installation. Test a small patch before extending it. See the [brush guide](brush-color.md) for other materials.

| Problem | What helped in Paint |
|---|---|
| Angular sunlight or heavy rings | Keep the disk small. Try sparse warm Airbrush around 40% opacity. Follow with short Watercolor touches around 30% near the disk and lighter touches around 15% farther out. Stop before the sky becomes speckled. |
| Equally spaced white cloud streaks | Sample the neighboring sky blue and soften selected ends. Leave gaps and vary the direction and length. |
| Snow looks painted on in stripes | At 130% compare the planes. Work warm Crayon into the rock face around 60% opacity, break the shaded side with cool blue-gray, then add brighter broken snow edges. Use 1 px Pencil only for the sharpest chips. |
| A pine looks round or the distant forest looks like a comb | Stagger the bough tips, taper toward the top, keep uneven gaps and vary tree heights. Place small lit clusters on the side facing the sun. |
| Yellow marks float over the field | Cover stray slashes with nearby olive. Follow the hill contours with broader midtones, then break the bright crest with bushes and shadow pockets. |
| Dark lines remain under the lake wash | A translucent wash left some lines visible. Cover only the stray marks with a locally matched opaque Brush. Add short, uneven horizontal marks in sampled blue-green and warm reflection colors around 45% opacity. Keep gaps between glints. For the sun, follow its position in the reference reflection, which can be offset from the disk. |
| Reeds and flowers look mechanical | Vary stem angles and clump widths. At 200–300% build small petal groups first, shade the lower petals, then add tiny centers, veins and tips with Pencil. Avoid outlining every petal. |

## Resume and export without losing work

- Reuse the existing artwork and reference. A reopened project can have the hidden source selected while the painting looks correct. Confirm the active thumbnail separately from visibility. A button labeled “Show layer” can mean the layer is currently hidden.
- If Paint loses focus, another window covers the canvas, the user moves the view or a dialog opens, stop the batch. Confirm the document, tool and last completed mark from a fresh view. Recalculate placement after any pan, zoom, window change or Layers panel change. Resume at the first missing mark.
- Check the actual tool and swatch after Color Picker. The Brushes menu may remember a previous preset while Pencil is active. Verify the result of a slider drag before applying many strokes.
- For an editable project and a preview, finish the requested detail first. Save a new **.paint** project with the reference hidden if it should be retained. Confirm the new name before exporting **PNG picture** with only artwork visible. In the observed version F12 kept the current format. Check the file type explicitly and confirm flattening only for the separate preview. Inspect the resulting PNG and preserve the original source.
