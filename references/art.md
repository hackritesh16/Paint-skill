# Drawing intelligence and visual quality

## Planning
Define aspect ratio, subject, style and constraints. Use normalized canvas coordinates, margin, rule of thirds or intentional symmetry. Estimate relative scale, negative space, perspective and focal point. Choose a coherent palette: background, local colors, midtones, shadows, highlights and accents. Establish a single light direction.

## Techniques
- Portrait: head bounding box, eye line, facial landmarks, hair silhouette, neck/shoulders; block values before detailing eyes, lips and hair. Compare proportions repeatedly.
- Landscape: horizon, distant low-contrast silhouettes, middle ground, foreground texture, sky gradient simulated with soft passes or close color bands.
- Cartoon: strong silhouette, consistent line weights, closed regions, flat fills and selective cel shading.
- Diagram: align to a grid, use native shapes and arrows, consistent spacing and legible labels.
- Still life / realistic objects: construction geometry, perspective, reflected light, cast shadows, material-specific highlights.
- Pixel art: zoom in, use pencil, consistent grid and limited palette.
- Abstract / typography: intentional hierarchy, spacing and contrast.

## Execution
Draw back to front. Use native shape fills for simple geometry and brushes for organic contours. Sample quadratic/cubic Bezier curves into polyline points where necessary; use enough points for smooth edges, not excessive jitter. Vary line weight where supported, and simulate gradients with ordered color bands or airbrush. Apply hatching, crosshatching and stippling deliberately. Keep small batches, preserve layer order, and use only colors/brushes actually selected.

## Critique loop
After each pass, inspect the canvas screenshot. Compare positions, proportions, value separation, palette, edge quality and clipping against the plan or reference. Identify specific corrections, undo the last incorrect operation or repair it with a local stroke. Reobserve after repair. Do not claim reference-perfect or photorealistic results unless the actual canvas supports the claim.
