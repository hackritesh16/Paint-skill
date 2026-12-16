# Paint Skill — AI Artist for Microsoft Paint

Teach a desktop-capable AI to draw natively in Windows Paint. The skill is model-agnostic: it needs an agent that can read instructions and inspect/control a Windows desktop. It does not supply an AI model, remote desktop connection, or autonomous vision API.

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
Initial implementation. Live Windows Paint integration and artistic quality are not yet verified. Some features depend on Paint version, device, region, account and entitlement. No fixed toolbar coordinates; a screenshot-capable agent is required for autonomous tool selection.
