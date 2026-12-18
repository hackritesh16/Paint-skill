"""Shared row planning for native Paint reference and repair batches."""
import json
from itertools import groupby


def validate_runs(max_run, min_block=0):
    if type(max_run) is not int or not 1 <= max_run <= 32:
        raise ValueError("max_run must be 1–32 pixels")
    if type(min_block) is not int or not (min_block == 0 or 2 <= min_block <= 64):
        raise ValueError("min_block must be 0 (off) or 2–64 pixels")


def _run_widths(pixels, w, h):
    # Cache rightward same-color lengths so a failed block search on a stripe
    # doesn't have to rescan the whole stripe for every candidate.
    widths = [[1] * w for _ in range(h)]
    for y, row in enumerate(widths):
        for x in range(w - 2, -1, -1):
            if pixels[x, y] == pixels[x + 1, y]:
                row[x] = 1 + row[x + 1]
    return widths


def _blocks(pixels, widths, x, y, stop, minimum):
    """Greedily choose the largest solid rectangle at each eligible start."""
    if not minimum or y + minimum > len(widths):
        return
    color = pixels[x, y]
    while x + minimum <= stop:
        width = stop - x
        best_w = best_h = 0
        for row in range(y + 1, len(widths)):
            if pixels[x, row] != color:
                break
            width = min(width, widths[row][x])
            if width < minimum:
                break
            height = row - y + 1
            if height >= minimum and width * height > best_w * best_h:
                best_w, best_h = width, height
        if best_w:
            yield x, best_w, best_h
            x += best_w
        else:
            x += 1


def write_batches(target, out, max_run, min_block=0, compact=False, repair_mask=None):
    """Write row-ordered batches. A repair mask selects only mismatched cells."""
    validate_runs(max_run, min_block)
    if repair_mask is not None and min_block:
        raise ValueError("Masked repairs require Pencil only")
    w, h = target.size
    pixels = target.load()
    widths = _run_widths(pixels, w, h) if min_block else None
    mask = repair_mask.load() if repair_mask is not None else None
    covered_until = [0] * w
    batches = []

    def point(x, y):
        return [x / max(1, w - 1), y / max(1, h - 1)]

    def pencil(groups, color, start, stop, y):
        for x in range(start, stop, max_run):
            end = min(x + max_run, stop) - 1
            points = [point(x, y)]
            if end != x:
                points.append(point(end, y))
            action = {"op": "click" if end == x else "stroke", "points": points}
            groups.setdefault(("pencil", color), []).append(action)

    for y in range(h):
        groups = {}
        # Every rectangle seen so far started above this row. If a column is
        # clear here it is also clear below, until this row adds a new block.
        row = (pixels[x, y] if y >= covered_until[x] and (mask is None or mask[x, y])
               else None for x in range(w))
        start = 0
        for color, run in groupby(row):
            stop = start + sum(1 for _ in run)
            if color is not None:
                for x, bw, bh in _blocks(pixels, widths, start, y, stop, min_block):
                    pencil(groups, color, start, x, y)
                    covered_until[x:x + bw] = [y + bh] * bw
                    action = {"op": "drag", "points": [point(x, y), point(x + bw - 1, y + bh - 1)]}
                    groups.setdefault(("rectangle-fill", color), []).append(action)
                    start = x + bw
                pencil(groups, color, start, stop, y)
            start = stop

        for (tool, color), actions in groups.items():
            # A shape can remain selected in Paint. Commit and verify each drag.
            limit = 1 if tool == "rectangle-fill" else 250
            for i in range(0, len(actions), limit):
                plan = {"actions": actions[i:i + limit]}
                batch = {"row": y, "tool": tool, "rgb": list(color),
                         "hex": "#%02X%02X%02X" % color, "actions": len(plan["actions"])}
                if compact:
                    batch["plan"] = plan
                else:
                    n = len(batches) + 1
                    name = f"repair-{n:05d}.json" if mask is not None else f"batch-{n:06d}.json"
                    (out / name).write_text(json.dumps(plan, separators=(",", ":")), encoding="utf-8")
                    batch["file"] = name
                batches.append(batch)

    tools = {b["tool"] for b in batches}
    manifest = {"width": w, "height": h, "zoom_percent": 100,
                "tool": "mixed" if len(tools) > 1 else next(iter(tools), "pencil"),
                "max_run_pixels": max_run, "min_block_pixels": min_block, "batches": batches}
    if "rectangle-fill" in tools:
        manifest["scan_order"] = "top-to-bottom by start row, rectangles may cover later rows"
        manifest["rectangle_fill"] = "Solid fill, no outline. Verify color and commit each shape."
        if "pencil" in tools:
            manifest["pencil_width_px"] = 1
    else:
        manifest["scan_order"] = "top-to-bottom, color grouped within each row"
        manifest["width_px"] = 1
    return manifest


def save_manifest(out, manifest, compact):
    options = {"separators": (",", ":")} if compact else {"indent": 2}
    with (out / "manifest.json").open("w", encoding="utf-8") as fp:
        json.dump(manifest, fp, **options)
