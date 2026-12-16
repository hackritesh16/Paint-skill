"""Prepare a self-contained local image-to-Paint job. Never imports images into Paint."""
import argparse
import json
from pathlib import Path
try:
    from .analyze import analyze_image, PRESETS
    from .reference import build
except ImportError:
    from analyze import analyze_image, PRESETS
    from reference import build

def prepare(image, output, mode="auto", quality="balanced", max_side=None, colors=None, max_run=8, min_block=0):
    analysis=analyze_image(image)
    if mode not in ("auto","artistic","faithful"):
        raise ValueError("Unknown drawing mode")
    side, count=PRESETS[quality]
    side=side if max_side is None else max_side
    count=count if colors is None else colors
    if not 8 <= side <= 512 or not (count == 0 or 2 <= count <= 256):
        raise ValueError("Resolution or palette outside supported range")
    out=Path(output)
    out.mkdir(parents=True,exist_ok=False)
    selected="faithful" if mode=="auto" else mode
    # Always provide a concrete executable native-stroke fallback, even for artistic jobs.
    manifest=build(image,out/"reference-plan",side,count,max_run,min_block)
    total=sum(b["actions"] for b in manifest["batches"])
    job={"source":str(Path(image).resolve()),"mode":selected,"quality":quality,
         "analysis":analysis,"manifest":"reference-plan/manifest.json",
         "comparison_preview":"reference-plan/target-preview.png",
         "canvas":{"width":manifest["width"],"height":manifest["height"]},
         "native_actions":total,"batches":len(manifest["batches"]),
         "artist_passes":["background","silhouettes","local colors","shadows","highlights","texture","details","review"],
         "instructions":["Read SKILL.md and references/reference-image.md.",
                         "Inspect reference visually. Select native tools and RGB values using live Paint controls.",
                         "Use manifest batches for faithful mode or as a fallback if artistic rendering is unsuitable.",
                         "Inspect each batch, compare the final canvas with the target, and correct discrepancies.",
                         "Do not import or paste the comparison preview."]}
    (out/"job.json").write_text(json.dumps(job,indent=2),encoding="utf-8")
    return job

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("image")
    p.add_argument("output")
    p.add_argument("--mode",choices=["auto","artistic","faithful"],default="auto")
    p.add_argument("--quality",choices=list(PRESETS),default="balanced")
    p.add_argument("--max-side",type=int)
    p.add_argument("--colors",type=int)
    p.add_argument("--max-run",type=int,default=8)
    p.add_argument("--min-block",type=int,default=0)
    a=p.parse_args()
    print(json.dumps(prepare(a.image,a.output,a.mode,a.quality,a.max_side,a.colors,a.max_run,a.min_block),indent=2))

if __name__=="__main__":
    main()
