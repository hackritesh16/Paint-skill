"""Prepare a self-contained local image-to-Paint job. Never imports images into Paint."""
import argparse
import json
from pathlib import Path

if __package__:
    from .analyze import analyze_image, PRESETS
    from .reference import add_options, build, validate_options
else:
    from analyze import analyze_image, PRESETS
    from reference import add_options, build, validate_options


def prepare(image, output, mode="auto", quality="balanced", max_side=None, colors=None,
            max_run=8, min_block=0, compact=False):
    if mode not in ("auto", "artistic", "faithful"):
        raise ValueError("Unknown drawing mode")
    if quality not in PRESETS:
        raise ValueError("Unknown quality preset")
    side, count = PRESETS[quality]
    side = side if max_side is None else max_side
    count = count if colors is None else colors
    validate_options(side, count, max_run, min_block)
    analysis = analyze_image(image)
    out = Path(output)
    out.mkdir(parents=True, exist_ok=False)
    selected = "faithful" if mode == "auto" else mode
    # Artistic jobs also provide a concrete native-stroke fallback.
    manifest = build(image, out / "reference-plan", side, count, max_run, min_block, compact)
    total = sum(b["actions"] for b in manifest["batches"])
    job = {
        "source": str(Path(image).resolve()), "mode": selected, "quality": quality,
        "analysis": analysis, "manifest": "reference-plan/manifest.json",
        "comparison_preview": "reference-plan/target-preview.png",
        "canvas": {"width": manifest["width"], "height": manifest["height"]},
        "native_actions": total, "batches": len(manifest["batches"]),
        "tool": manifest["tool"], "max_run_pixels": max_run, "min_block_pixels": min_block,
        "compact": compact,
        "artist_passes": ["background", "silhouettes", "local colors", "shadows",
                          "highlights", "texture", "details", "review"],
        "instructions": [
            "Read SKILL.md and references/reference-image.md.",
            "Inspect the reference and verify the target dimensions and palette before drawing.",
            "Use manifest batches for faithful mode or as a fallback if artistic rendering is unsuitable.",
            "Select each batch's tool and RGB in Paint. Use full-opacity 1 px Pencil for pencil batches.",
            "For rectangle-fill, test solid fill with no outline first. Verify and commit each shape.",
            "Inspect each batch, compare the final canvas with the target, and correct discrepancies.",
            "Do not import or paste the comparison preview.",
        ],
    }
    (out / "job.json").write_text(json.dumps(job, indent=2), encoding="utf-8")
    return job


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("image")
    p.add_argument("output")
    p.add_argument("--mode", choices=["auto", "artistic", "faithful"], default="auto")
    p.add_argument("--quality", choices=list(PRESETS), default="balanced")
    add_options(p)
    a = p.parse_args()
    job = prepare(a.image, a.output, a.mode, a.quality, a.max_side, a.colors,
                  a.max_run, a.min_block, a.compact)
    print(json.dumps(job, indent=2))


if __name__ == "__main__":
    main()
