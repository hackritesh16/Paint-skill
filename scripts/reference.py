"""Plan top-to-bottom native Pencil strokes from a reference image."""
import argparse
import json
from pathlib import Path
from PIL import Image, ImageOps

def build(source, output, max_side=96, colors=32, max_run=8):
    if not 8 <= max_side <= 512 or not (colors == 0 or 2 <= colors <= 256):
        raise ValueError("max_side must be 8–512; colors must be 0 (exact RGB) or 2–256")
    if not 1 <= max_run <= 32:
        raise ValueError("max_run must be 1–32 pixels")
    with Image.open(source) as original:
        im = ImageOps.exif_transpose(original).convert("RGBA")
        im.thumbnail((max_side, max_side), Image.Resampling.LANCZOS)
        bg = Image.new("RGBA", im.size, "white")
        bg.alpha_composite(im)
        rgb = bg.convert("RGB")
    target = rgb if colors == 0 else rgb.quantize(colors=colors, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).convert("RGB")
    w,h = target.size
    pixels = target.load()
    def point(x,y):
        return [x/max(1,w-1), y/max(1,h-1)]
    out = Path(output)
    out.mkdir(parents=True, exist_ok=False)
    batches = []
    # A row is completed before any lower row. Within a row only,
    # reuse colors in first-appearance order and retain left-to-right run order.
    for y in range(h):
        groups = {}
        x = 0
        while x < w:
            color = pixels[x,y]
            end = x
            while end+1 < w and end-x+1 < max_run and pixels[end+1,y] == color:
                end += 1
            points = [point(x,y)]
            if end != x:
                points.append(point(end,y))
            groups.setdefault(color,[]).append({"op":"click" if x==end else "stroke","points":points})
            x = end+1
        for color, actions in groups.items():
            for start in range(0,len(actions),250):
                batch = actions[start:start+250]
                name = f"batch-{len(batches)+1:06d}.json"
                (out/name).write_text(json.dumps({"actions":batch},separators=(",",":")),encoding="utf-8")
                batches.append({"file":name,"row":y,"rgb":list(color),"hex":"#"+"".join(f"{v:02X}" for v in color),"actions":len(batch)})
    target.save(out/"target-preview.png")
    manifest={"width":w,"height":h,"tool":"pencil","width_px":1,"zoom_percent":100,
              "background":"white","scan_order":"top-to-bottom, color grouped within each row",
              "max_run_pixels":max_run,"palette_mode":"exact-resampled-rgb" if colors==0 else "quantized",
              "batches":batches}
    (out/"manifest.json").write_text(json.dumps(manifest,indent=2),encoding="utf-8")
    return manifest

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("source")
    p.add_argument("output")
    p.add_argument("--max-side",type=int,default=96)
    p.add_argument("--colors",type=int,default=32,help="0 preserves RGB of the resized target")
    p.add_argument("--max-run",type=int,default=8,help="1 uses individual pixel clicks")
    a=p.parse_args()
    m=build(a.source,a.output,a.max_side,a.colors,a.max_run)
    print(f"Planned {m['width']}x{m['height']} pixels; {len(m['batches'])} row-ordered batches. Preview is for comparison only.")

if __name__=="__main__":
    main()
