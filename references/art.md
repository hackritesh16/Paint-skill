# From a prompt to a Paint drawing

**Badi shape → rang → saaya → roshni → chhoti detail.** If the subject is hard to recognize at fit view, fix the outline and large light and dark areas before adding more marks.

## Plan the first minute

1. Read the nouns and verbs. “A fox asleep on its tail” needs a curled body, closed eyes and contact between the nose and tail. “A fox jumping” needs an extended line of action and daylight between the paws and ground. Translate each important word into something visible.
2. Choose the requested aspect ratio. Leave room in front of the gaze or movement. Estimate the outer box and three landmarks using fractions of the canvas. Plan them mentally or in your work notes to avoid stray construction marks on the final drawing.
3. Pick one light direction. Start with a dark, a midtone and a light. Keep the strongest contrast near the focal point. Add hue variations once the silhouette works. If matching a reference, use its own colors, proportions and landmarks.
4. List what overlaps what. Draw distant surfaces first. Let a foreground shape hide a simple background join. For example, draw the hill behind the tree as one connected slope, then add the trunk and leaves. This saves tracing around every leaf.
5. Choose one test area. Decide what must be true before repeating it, such as a filled petal with no spill, a clean eye curve or a dark-to-light wash without bands.

## Choose a construction that fits the subject

| Subject | Block in first | Add next | Check before detail |
|---|---|---|---|
| Face or portrait | Head tilt, skull, jaw, neck and shoulder slope | Curved centerline, brow line, eye corners, nose base and mouth corners. Group hair into dark masses. | Compare the spaces between features and both sides of the jaw. Keep the far side shorter in a turned view if the reference shows it. |
| Full figure | Gesture from head through spine to weight-bearing foot | Rib cage and pelvis as tilted masses, limbs as tapered cylinders, hands as simple wedges | Compare joint positions and gaps between arms and torso. Check the support foot and ground contact before clothing folds. |
| Animal or cartoon | One mass each for torso and head, plus the action line | Overlap ears, muzzle, paws and tail. Use clean fills and one connected shadow. | Can the pose be read without fur? Try the [sleeping fox](../examples/sleeping-fox.md). |
| Landscape | Horizon, sky, distant shapes, near silhouettes | Lighten distant contrasts, darken contact shadows and vary foreground texture | Check the horizon, scale with distance and reflected landmarks. See the [lake study](brush-color.md). |
| House, street or vehicle | Horizon and vanishing direction, then a simple box | Align windows or wheels to the same receding edges. Use ellipses for wheels and arcs for fenders. | Compare roof and sill convergence, wheel contact and relative size. |
| Still life or product | Axis, widest points, top and bottom ellipses | Form shadow around the object, contact shadow beneath, then cast shadow away from light | Check ellipse alignment and shadow direction. Reserve tiny hard highlights for glossy surfaces. |
| Poster, diagram or logo | Outer margins, alignment grid, title area and boxes | Use native shapes, route arrows through gaps, add text last | Read labels at intended viewing size and check every arrowhead and spelling before committing. |
| Pixel sprite | Small grid, silhouette and negative spaces | Build clusters, then single-pixel corners and glints with 1 px Pencil | View at 100%. Remove isolated noise unless it conveys a feature. Follow faithful row order when copying pixels. |
| Abstract or decorative pattern | Largest rhythm and deliberate empty spaces | Vary one feature at a time, such as scale, angle or color | Look for accidental tangencies and crowded edges. |

## Spend fewer strokes without losing the form

**Flat color.** A solid ellipse can establish a head in one drag. Use Color 1 and Color 2 according to the actual fill preview. Commit the shape before starting the next one. For an irregular flat area close the outline, inspect the seam, then Fill from well inside. If a fill escapes, undo that fill, close the opening and try again. Textured or anti-aliased edges can leave halos. Repair those edges locally.

**Curves.** Start at one landmark, pass through the point of greatest bend and end at the next landmark. Put points closer together where the direction changes quickly. For a smooth computer-controlled arc from A to B, choose a control point C on the bulging side and sample the quadratic below. C pulls the curve toward it. The curve need not pass through C.

```text
P(t) = (1-t)² A + 2(1-t)t C + t² B       0 ≤ t ≤ 1
A = (100,200)   C = (150,140)   B = (200,200)
P(0), P(.25), P(.5), P(.75), P(1)
(100,200) → (125,178) → (150,170) → (175,178) → (200,200)
```

Use one held drag through those points. Lift before the next independent line. If only endpoint drags are available, use Paint's Curve tool and inspect its handles. Use native Text for readable lettering.

**Shade by material.** Paint the midtone body, then the connected shadow, then the lit plane. For a matte ball, turn a broad curved shadow away from the light and put the darkest contact just underneath. For metal, use narrow adjacent light and dark reflections along the form. For fur, place short tapered groups along the growth direction, leaving some quiet areas. For glass, keep much of the background visible, interrupt it near the rim and add a few high-contrast glints. Test [brush overlap](brush-color.md) on the relevant base color.

**Check at two scales.** At fit view compare silhouette, balance, perspective, value grouping and clipped edges. Zoom in to inspect joins, stray pixels, grain and text. Repair the largest visible error first. If a local correction already reads correctly at both scales, move on. Save or export only as requested.
