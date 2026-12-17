# Brush and color guide for Microsoft Paint

**Rang Color Picker ya Color 1 se chuno. Brush se tay hota hai ki woh rang kitna saaf, halka, daanedaar ya gehra dikhega.** Ek hi drawing layer par pehle base, phir saaya, phir roshni lagao. Har rang ke liye nayi layer banane ki zaroorat nahi hai.

A selected RGB value describes the paint you picked. The mark you see also depends on coverage, the surface underneath, opacity, stroke direction and overlap. For example, a pale sky blue can look solid under Pencil, speckled over a dark hill with Airbrush, or like a light veil over the same hill with Watercolor. Check the **painted mark** as well as the swatch.

## Choose the method before the brush

- **Match individual pixels.** Use [the reference layer loop](reference-layer.md) with a 1 px Pencil at full opacity. Work top to bottom, left to right. Click a single pixel or join up to 8 identical adjacent pixels in one row by default. End the stroke before any color change. Keep the target's original colors for this task unless a reduced palette was chosen.
- **Paint by hand with visible texture.** Map the big shapes against the reference. Work in small sections from top to bottom. Within a section, lay in the local color, add the shadow shapes, then the lit planes and a few bright accents. Recheck the silhouette before starting the next section. Use the table below.
- **Both brushwork and close matching requested.** Use [faster native brushwork](fast-painting.md) for brush sizing, color reuse, tested opacity examples and local repairs. Follow the reference boundaries and sample locally for each small patch. Keep fine edges precise with Pencil. Textured interiors can change RGB. If exact pixels are required throughout, use the first method throughout. Describe any approximations honestly.
- **Manual Paint only.** Use Paint's own controls for picking and drawing. Skip helper scripts, generated substitutes and pasted previews.

## What each mark does to color

These are suggested starting points, not measured presets. Paint versions and input devices differ. Use the brush names and widths actually available. Widths below are in **canvas pixels** for an illustration about 1,500 px wide. Reduce them for smaller subjects. Keep the whole footprint within the intended surface.

| Tool | How the selected color can look | Try this stroke | If it goes wrong |
|---|---|---|---|
| Pencil | A hard dot or line. At full opacity the interior should match the selected RGB. | 1 px dots for bright flecks, short broken strokes for twigs or a sharp snow edge. | If it looks fuzzy, zoom in and check the active tool. Natural pencil is a separate brush. |
| Brush | A fairly even center with a rounded edge. The rim can show some of the base. | 4–16 px overlapping dabs for the body of a cloud or a connected crown of leaves. | If the edge looks like beads, vary the size and cut back into it with the neighboring sky color. |
| Calligraphy brush | Direction changes the width of the colored band. A broad face puts down more visible color. | 3–9 px angled strokes along a rock plane or a nearby reed. Turn the direction to find the narrow edge. | If every leaf is a stripe, alternate short and broad marks and leave dark openings. |
| Calligraphy pen | A crisp directional edge. The narrow side can make bright color less dominant. | 2–5 px flicks from a grass clump toward the tips or along small branch forks. | If the mark reads like lettering, break the rhythm and switch to Pencil for the tips. |
| Airbrush | Separate dots let the undercolor show. More dots make the selected color more prominent. | 15–45 px brief scattered passes with a close midtone for haze or a warm halo. | If it looks dusty, use a closer color and fewer passes. Keep spray off sharp ridges. |
| Oil brush | Streaks of dense color can leave a broken, bristled edge. | 5–16 px short, overlapping strokes down a mountain face or across sunlit leaf masses. | If parallel grooves dominate, break up the ends with small dabs in a second local tone. |
| Crayon | Grain leaves bits of the base visible. It can look lighter on a pale ground and darker on a dark ground. | 4–12 px irregular touches for bark, rough stone or dry grass. | If the surface looks full of holes, establish a solid midtone first. |
| Marker | A broad tint. Separate overlapping strokes can make darker seams or stronger color. | 6–18 px single passes inside a shadow shape. Check a second pass before extending it. | If seams show, use a solid Brush with the shadow color sampled directly. |
| Natural pencil | Broken, grainy lines soften the apparent contrast of fine marks. | 2–6 px short hatching along bark, rock cracks and clumps of distant foliage. | If it disappears at normal size, strengthen the underlying shadow shape before adding more grain. |
| Watercolor brush | A thin-looking wash can retain the underlying color. Overlaps can build a stronger tint. | 12–35 px soft patches in neighboring sky or lake tones. Let some of the base show. | If a patch turns muddy, undo the last wash and use a sampled intermediate tone. |

### Compare brushes on the same two colors

When behavior is uncertain, use a separate disposable canvas if available. Preserve the open drawing and its unsaved state. Never add a swatch layer to the user's picture.

1. Put a pale blue patch (`#A7CDEB`) next to a dark blue patch (`#294665`). Select warm cream (`#FFE4AF`) as Color 1.
2. Make one short mark across their boundary. Lift the pointer, then overlap half of that mark with a second one. Compare one pass with two. For calligraphy, also compare two perpendicular directions.
3. Check the center, the edge and the overlap. A covered center looks similar on both bases. A translucent or grainy mark reveals the two bases. For spray, look at the density of dots across the patch.
4. Pick a center pixel and inspect Edit colors if numeric values are shown. Picking changes the active swatch, so restore the cream before comparing another brush. Keep width and opacity comparable where possible.
5. Use the observed behavior for this installation. Record the brush, width, opacity if exposed, base, chosen RGB and result if the difference matters. Do not treat a slider's internal position as a pixel width.

## Pick colors from the right place

**Pehle artwork chhupao, phir reference se rang uthao. Reference chhupane ke baad drawing layer ko dikhakar select karo.** Check the eye and the selected row separately.

1. Find the same landmark on both layers. Record the canvas position, not a permanent screen position. Keep placement and zoom fixed for the pick and stroke.
2. Hide the drawing, show the reference and select its row. Check that only the source image is visible over the background. Selecting the lower layer alone can leave the upper paint in the picker's way.
3. Use Color Picker on the desired pixel. For a material's base color, pick inside the shape, away from a blended edge. Sample the edge separately when reproducing it. For exact work, pick the actual target even when it is an edge.
4. Confirm Color 1. Names like “Dark green” cover many RGB values. Read the numbers in Edit colors when precision matters. Close the dialog without changing the pick.
5. Hide the reference, show the drawing and select its row. Check the active tool after picking. Paint may already have switched back to Pencil or a brush. Verify size, opacity and swatch again, then make the mark.
6. Look at the drawing alone. If the first mark lands off target, undo only that mark, check zoom and alignment, and resample before continuing.

**Zoom matters.** At 60% a 10 px feature spans about 6 screen pixels. A pointer cannot reliably address every source pixel at that scale. Use fit view for composition. For individual pixels zoom in until neighboring cells are clearly distinguishable, for example 400% if available. Check the canvas coordinate readout or grid. After zooming, panning or opening a panel, locate the canvas again. Work in overlapping views, remembering the last completed canvas row and column.

**Layer controls can describe the next action.** In the observed Paint session, “Show layer” meant the layer was hidden and “Hide layer” meant it was visible. A hidden but selected layer can prevent drawing. Verify the actual thumbnail and canvas before clicking. Resume with the existing reference and artwork. Preserve unrelated layers.

## Worked example — a sunlit mountain lake

For a brush study, sample a shadow, midtone and light from **each material**. These illustrative hex values are fallback examples for an original scene. They were not measured from a reference. A supplied picture takes priority.

| Surface | Shadow | Midtone | Light | What to look for |
|---|---|---|---|---|
| Sky | `#508FD2` | `#80B6E7` | `#C8DAE7` | Blue overhead, paler near the horizon |
| Cloud | `#A7AEC5` | `#DADDE6` | `#FFF0D4` | Cool underside, warm sun-facing tufts |
| Mountain rock | `#304C73` | `#5578A0` | `#91A5BA` | Different values on neighboring planes |
| Snow | `#879FC1` | `#D9E3EF` | `#FFF6E6` | Blue recesses between bright ridges |
| Foliage | `#203928` | `#50632A` | `#ADAF40` | Deep interior peeking through lit clusters |
| Meadow | `#465625` | `#849033` | `#D4BB54` | Olive ground with broken golden patches |
| Lake | `#24485D` | `#427FA8` | `#A1C9DB` | Dark bank reflections and pale sky gaps |
| Shore rock | `#433F39` | `#817763` | `#C6B593` | Dark contact with grass and a lit upper face |

### From the top of the picture down

1. **Sky and sun.** Compare the top, middle and horizon blues. Bridge obvious stripes with a color sampled between them. Place a sparse warm halo with Airbrush, then a small pale center with Brush. Keep the brightest area small. Build clouds as uneven connected masses with soft undersides and a few sharper lit rims.
2. **Peaks.** Mark the summit, saddle and foot of each slope. Follow the changing contour with short joined marks. Fill the mountain body before snow. Angle the shadow planes down the gullies. Leave breaks of rock between irregular snow patches. Two equal white stripes will flatten the ridge.
3. **Tree line and hills.** Keep distant trees close to the hill color. Group several into one silhouette, break the top with a few tips and vary the gaps. Follow the bends of the hills with short patches of olive and yellow-green. Check where the hill meets the water.
4. **Near trees.** Connect canopy shadows to the branch structure. For a broadleaf tree, group leaves into unequal masses with small sky holes. For a pine, widen the groups downward and stagger branch ends. Add midtone clusters, then light on the sun-facing edges. Avoid evenly spaced dots and identical paired branches.
5. **Water.** Align reflections below the objects that cast them. Break their vertical shapes with short horizontal ripples of different lengths. Pick water colors from the reflection itself. Keep the strongest warm glints in a narrow, interrupted path below the sun.
6. **Bank and foreground.** Follow both edges of the lake. Close accidental white wedges with the local ground or water color before drawing grass. Add a contact shadow beneath each rock, a midtone body and a small lit face. Overlap a few bases with grass. Vary flower sizes and leave quieter gaps between clusters.

### A small patch in practice

For one sunlit canopy patch, put down a connected dark olive shape with Brush. Touch its upper-right side with three unequal midtone dabs using Oil brush if light comes from the upper right. Leave a gap where a branch passes through. Place one or two yellow-green flecks on the lit edge with Natural pencil. Zoom out. If the flecks float, reconnect them with a midtone. If the crown looks flat, restore a shadow pocket. Repeat with a different grouping on the next patch.

## Decide what to fix first

| Symptom | Next action |
|---|---|
| The painting looks complete only with the source showing | Hide the source. Locate exposed background and missing silhouettes before adding texture. |
| The picked shade resembles the old artwork | Hide the upper drawing, select the visible source, pick again and compare the RGB. |
| Correct swatch, wrong painted color | Check opacity, underlying paint and overlapping passes. For an exact pixel switch to full-opacity 1 px Pencil. |
| A stroke misses its landmark | Check the active layer, zoom, scroll and canvas origin. Re-map the landmark after moving the view. |
| The scene looks like straight bands or repeated stamps | Compare contour breaks, spacing and shadow shapes. Repair one small section with varied edges before continuing. |
| A large white hole remains near textured edges | Inspect at detail zoom. Close the missing base with a controlled brush. Avoid a flood fill through a broken boundary. |
| Tiny details vanish at fit view | Correct the large light and dark shapes first. Judge fine grain close up. |

Review with the reference hidden at fit view and at detail zoom. Compare the same landmarks with the source alone. Check all four edges, shoreline gaps, detached marks, accidental repeats and the main light direction. Keep work in progress distinct from a finished redraw. For a handoff, report which layer is visible and selected, active tool, color, zoom, last completed region and remaining fixes. Save or export only as requested.
