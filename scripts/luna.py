"""Read native Paint batches as canvas pixels. Only --draw sends mouse input."""
import argparse
import json
from pathlib import Path
import re

if __package__:
    from . import paint
else:
    import paint


def read_plan(folder, batch):
    if ("plan" in batch) == ("file" in batch):
        raise ValueError("Expected one inline plan or local batch file")
    if "plan" in batch:
        return batch["plan"]
    filename = batch["file"]
    if not isinstance(filename, str) or not re.fullmatch(r"[A-Za-z0-9_-]+\.json", filename):
        raise ValueError("Batch files must be named JSON files beside the manifest")
    path = (folder / filename).resolve()
    if path.parent != folder or path.suffix != ".json":
        raise ValueError("Batch files must be JSON files beside the manifest")
    return json.loads(path.read_text(encoding="utf-8"))


def read_step(folder, manifest, number):
    batch = manifest["batches"][number - 1]
    actions = paint.validate(read_plan(folder, batch))
    if len(actions) != batch["actions"]:
        raise ValueError("Batch action count does not match manifest")
    rgb = batch["rgb"]
    if not isinstance(rgb, list) or len(rgb) != 3 or any(type(v) is not int or not 0 <= v <= 255 for v in rgb):
        raise ValueError("Expected three RGB channels in 0-255")
    tool = batch.get("tool", manifest.get("tool"))
    if tool == "pencil":
        if (manifest.get("width_px", 1) != 1 or manifest.get("pencil_width_px", 1) != 1
                or any(a["op"] == "drag" for a in actions)):
            raise ValueError("Expected 1 px Pencil clicks or strokes")
        settings = "1 px Pencil, full opacity"
    elif tool == "rectangle-fill":
        if len(actions) != 1 or actions[0]["op"] != "drag":
            raise ValueError("Expected one filled rectangle drag")
        settings = "Rectangle, no outline, solid fill. Verify fill swatch and commit after drag."
    else:
        raise ValueError("Unsupported batch tool")
    w, h = manifest["width"], manifest["height"]
    pixels = [
        {"op": a["op"], "points": [[round(x * (w-1)), round(y * (h-1))] for x, y in a["points"]]}
        for a in actions
    ]
    for action in pixels:
        points = action["points"]
        x, y = points[0]
        end_x, end_y = points[-1]
        if y != batch.get("row", y):
            raise ValueError("Action starts outside its declared row")
        if tool == "rectangle-fill":
            if end_x <= x or end_y <= y:
                raise ValueError("Expected a rectangle from top left to bottom right")
        elif len(points) > 2 or end_y != y or not 1 <= end_x - x + 1 <= manifest.get("max_run_pixels", w):
            raise ValueError("Invalid horizontal Pencil run")
    step = {"batch": number, "tool": tool, "settings": settings,
            "rgb": rgb, "hex": "#%02X%02X%02X" % tuple(rgb), "actions_px": pixels}
    return step, actions


def show(path, batch=None, count=1, draw=False):
    if draw and (batch is None or count != 1):
        raise ValueError("Drawing requires one explicit --batch N and --count 1")
    start = 1 if batch is None else batch
    if start < 1 or not 1 <= count <= 32:
        raise ValueError("Batch numbers start at 1. Choose a count from 1 to 32.")
    path = Path(path).resolve()
    manifest = json.loads(path.read_text(encoding="utf-8"))
    size = manifest["width"], manifest["height"]
    if any(type(n) is not int or n < 1 for n in size):
        raise ValueError("Expected positive integer canvas dimensions")
    total = len(manifest["batches"])
    if start > total and (total or batch is not None):
        raise ValueError(f"Batch {start} outside manifest with {total} batches")
    selected = [read_step(path.parent, manifest, n)
                for n in range(start, min(start + count, total + 1))]
    steps = [step for step, _ in selected]
    print(json.dumps({"canvas_px": size, "total_batches": total, "steps": steps}), flush=True)
    if draw:
        paint.draw(selected[0][1], canvas_size=size)


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("manifest", help="Path to reference or repair manifest.json")
    parser.add_argument("--batch", type=int, help="First batch number, starting at 1")
    parser.add_argument("--count", type=int, default=1, help="Preview up to 32 consecutive batches")
    parser.add_argument("--draw", action="store_true", help="Run one batch on calibrated Windows Paint at 1:1")
    args = parser.parse_args()
    try:
        show(args.manifest, args.batch, args.count, args.draw)
    except (OSError, KeyError, TypeError, ValueError, RuntimeError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
