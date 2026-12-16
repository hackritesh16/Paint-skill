# Native tool playbook

Start with a fresh Paint screenshot. Open the relevant menu, read actual labels/tooltips, and record the discovered options. Click only verified controls, dismiss menus safely, and verify the active tool. If a tool is missing, use the nearest supported alternative and tell the user if the result differs.

For specific brush widths, how marks change over different base colors, and examples of shading, read [Brush and color guide](brush-color.md). Verify the active canvas tool after using Color Picker. The Brushes menu can remember a previous preset while the separate Pencil tool is active.

| Tool family | Procedure and intent |
|---|---|
| Pencil / brush | Choose the required style, width and color; drag through planned points. Keep strokes continuous and use short paths for curves. |
| Standard brush | Clean outlines and solid color bands. |
| Calligraphy brushes 1/2 | Directional broad/narrow strokes; follow stroke direction and angle inherent in the brush. |
| Airbrush / spray | Use short repeated passes for soft transitions, avoid excessive dwell. |
| Oil brush | Build textured opaque strokes in the light direction. |
| Watercolor | Build translucent-looking passes if available. |
| Crayon / natural pencil | Grain, sketching, hair and rough surfaces. |
| Marker | Bold lines and broad blocks; inspect actual blending behavior. |
| Any additional brush | Inspect preview/tooltip and test only on a disposable blank canvas if behavior is unclear. |
| Size / thickness | Select actual width via menu or slider; verify value or preview. Opacity or pressure only if the app/input exposes it. |
| Palette / Edit colors | Set foreground/primary and secondary colors as available. Open custom-color dialog, enter exact R/G/B (0–255) or hex if shown, accept, verify swatch. Convert hex to RGB if needed. |
| Eyedropper | Isolate the intended source before picking. Verify the swatch, restore the visible drawing layer and check the active tool. See the [layer loop](reference-layer.md). |
| Fill bucket | Close boundaries first. Click strictly inside the intended region and inspect for leaks; undo a bad fill immediately. |
| Eraser | Choose size, inspect transparency/background behavior, erase short paths; avoid neighboring edges. |
| Line / curve | Select native shape and outline settings. Drag endpoints; for curve, use actual displayed control behavior. |
| Rectangle / rounded rectangle / ellipse | Drag bounding box; choose fill and outline options before committing. Use Shift only if verified to constrain proportions. |
| Polygon / triangle / diamond / arrows / stars / callouts / other shapes | Discover gallery; select appropriate native shape and drag or click vertices according to actual behavior. |
| Shape outline / fill | Choose none, solid or available texture, primary/secondary colors and stroke width. Check preview before committing. |
| Text | Draw text box, set font, size, bold/italic/underline and color/background if available, type requested text, verify before committing. |
| Selection | Choose rectangular/free-form or available object select; drag boundary. Move, copy, cut, paste, delete, invert or select all only as required. |
| Transparent selection | Verify which background color becomes transparent; not equivalent to an alpha layer. |
| Crop / canvas resize | Distinguish image resampling from canvas resizing. Confirm aspect ratio, dimensions and clipping before applying. |
| Resize / skew | Choose pixels/percentage, preserve aspect ratio unless requested, inspect result. |
| Rotate / flip | Apply intended orientation to selection or full image; verify affected scope. |
| Layers / transparency | If available, add/name/select/reorder/hide/duplicate/merge layers as exposed; draw on correct layer. Never flatten or delete layers unintentionally. Check alpha in a transparent PNG. |
| Zoom / pan / view | Inspect at fit and detail zoom. Recalibrate after any canvas movement. Discover grid/rulers/full-screen if present. |
| Undo / redo | Correct latest operation only; check screenshot before additional undo. |
| File operations | New/open/save/save as, print or export only when requested. Preserve original file and unsaved work. |
| AI-enabled tools | Background removal, object selection, generative erase, Image Creator, Cocreator or other detected features may be version/device/account dependent. Do not invoke unless specifically requested; never substitute generated art for native drawing. |

Source for evolving Windows Paint capabilities: https://www.microsoft.com/en-us/windows/paint and https://support.microsoft.com/en-us/windows/ai/ai-apps/use-copilot-pc-features-in-paint .
