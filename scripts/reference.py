"""Plan native Pencil strokes and optional solid rectangles from a reference image."""
import argparse
from pathlib import Path

from PIL import Image, ImageOps

if __package__:
    from .raster import save_manifest, validate_runs, write_batches
else:
    from raster import save_manifest, validate_runs, write_batches


def validate_options(max_side, colors, max_run, min_block):
    if type(max_side) is not int or not 8 <= max_side <= 512:
        raise ValueError("max_side must be 8–512 pixels")
    if type(colors) is not int or not (colors == 0 or 2 <= colors <= 256):
        raise ValueError("colors must be 0 (exact target RGB) or 2–256")
    validate_runs(max_run, min_block)


def build(source, output, max_side=96, colors=32, max_run=8, min_block=0, compact=False):
    validate_options(max_side, colors, max_run, min_block)
    with Image.open(source) as original:
        im = ImageOps.exif_transpose(original).convert("RGBA")
        im.thumbnail((max_side, max_side), Image.Resampling.LANCZOS)
        bg = Image.new("RGBA", im.size, "white")
        bg.alpha_composite(im)
        target = bg.convert("RGB")
    if colors:
        target = target.quantize(colors=colors, method=Image.Quantize.MEDIANCUT,
                                 dither=Image.Dither.NONE).convert("RGB")

    out = Path(output)
    out.mkdir(parents=True, exist_ok=False)
    manifest = write_batches(target, out, max_run, min_block, compact)
    manifest["background"] = "white"
    manifest["palette_mode"] = "quantized" if colors else "exact-resampled-rgb"
    target.save(out / "target-preview.png")
    save_manifest(out, manifest, compact)
    return manifest


def add_options(parser, max_side=None, colors=None):
    parser.add_argument("--max-side", type=int, default=max_side,
                        help="maximum target side in pixels (8–512)")
    parser.add_argument("--colors", type=int, default=colors,
                        help="2–256 colors, or 0 to keep the white-composited resized target RGB")
    parser.add_argument("--max-run", type=int, default=8,
                        help="Pencil run limit in pixels (1–32, default 8)")
    parser.add_argument("--min-block", type=int, default=0,
                        help="use solid rectangles at least N pixels wide and tall (2–64, default 0 off)")
    parser.add_argument("--compact", action="store_true",
                        help="store actions in manifest.json instead of individual batch files")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("source")
    p.add_argument("output")
    add_options(p, max_side=96, colors=32)
    a = p.parse_args()
    m = build(a.source, a.output, a.max_side, a.colors, a.max_run, a.min_block, a.compact)
    print(f"Planned {m['width']}x{m['height']} pixels in {len(m['batches'])} batches "
          f"({m['tool']}). Read each batch's tool. Preview is for comparison only.")


if __name__ == "__main__":
    main()
