"""Compare an exact-size canvas screenshot to the target and plan native Pencil repairs."""
import argparse
import json
from pathlib import Path

from PIL import Image, ImageChops, ImageStat

if __package__:
    from .raster import save_manifest, validate_runs, write_batches
else:
    from raster import save_manifest, validate_runs, write_batches


def repair(target, actual, output, tolerance=0, max_run=8, compact=False):
    validate_runs(max_run)
    if type(tolerance) is not int or not 0 <= tolerance <= 255:
        raise ValueError("Tolerance must be 0–255")
    with Image.open(target) as t, Image.open(actual) as a:
        if t.size != a.size:
            raise ValueError("Canvas screenshot must match target pixel dimensions; recalibrate instead of resampling")
        rgb = t.convert("RGB")
        errors = ImageChops.difference(rgb, a.convert("RGB"))

    # Tolerance applies per channel. Mean error still includes every pixel.
    r, g, b = errors.split()
    worst = ImageChops.lighter(ImageChops.lighter(r, g), b)
    mask = worst.point(lambda v: 255 if v > tolerance else 0)
    bad = mask.histogram()[255]
    count = rgb.width * rgb.height
    out = Path(output)
    out.mkdir(parents=True, exist_ok=False)
    result = write_batches(rgb, out, max_run, compact=compact, repair_mask=mask)
    result.update(tolerance=tolerance, mismatched_pixels=bad,
                  match_fraction=1 - bad / count,
                  mean_absolute_channel_error=sum(ImageStat.Stat(errors).sum) / (count * 3))
    save_manifest(out, result, compact)
    return result


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("target")
    p.add_argument("actual")
    p.add_argument("output")
    p.add_argument("--tolerance", type=int, default=0, help="allowed per-channel difference (0–255)")
    p.add_argument("--max-run", type=int, default=8, help="Pencil run limit in pixels (1–32, default 8)")
    p.add_argument("--compact", action="store_true", help="store actions in manifest.json instead of individual batch files")
    a = p.parse_args()
    result = repair(a.target, a.actual, a.output, a.tolerance, a.max_run, a.compact)
    if a.compact:
        result["batches"] = len(result["batches"])
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
