"""Convert a local reference image into native pencil stroke batches, not an import.
The desktop agent selects each RGB color in Paint and runs paint.py on each batch.
"""
import argparse
import json
from pathlib import Path
from PIL import Image, ImageOps

def build(source, output, max_side=96, colors=32):
    if not 8 <= max_side <= 512 or not 2 <= colors <= 256:
        raise ValueError("max_side must be 8–512; colors must be 2–256")
    with Image.open(source) as original:
        im = ImageOps.exif_transpose(original).convert("RGBA")
        im.thumbnail((max_side, max_side), Image.Resampling.LANCZOS)
        bg = Image.new("RGBA", im.size, "white")
        bg.alpha_composite(im)
        rgb = bg.convert("RGB")
    indexed = rgb.quantize(colors=colors, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    w, h = indexed.size
    palette = indexed.getpalette()
    groups = {}
    # Canvas calibration must cover exactly the target image pixels at 100% zoom.
    # Centers of the first and last pixels are normalized to 0 and 1.
    def point(x, y):
        return [x / max(1, w-1), y / max(1, h-1)]
    for y in range(h):
        x = 0
        while x < w:
            c = indexed.getpixel((x,y))
            end = x
            while end+1 < w and indexed.getpixel((end+1,y)) == c:
                end += 1
            p = [point(x,y)]
            if end != x:
                p.append(point(end,y))
            groups.setdefault(c, []).append({"op":"click" if x==end else "stroke","points":p})
            x = end+1
    out = Path(output)
    out.mkdir(parents=True, exist_ok=False)
    batches = []
    for c, actions in sorted(groups.items()):
        color = palette[c*3:c*3+3]
        # Cap each batch to allow visual checks and safe stopping.
        for start in range(0,len(actions),250):
            batch = actions[start:start+250]
            name = f"batch-{len(batches)+1:05d}.json"
            (out/name).write_text(json.dumps({"actions":batch}, separators=(",",":")), encoding="utf-8")
            batches.append({"file":name,"rgb":color,"hex":"#"+"".join(f"{v:02X}" for v in color),"actions":len(batch)})
    indexed.convert("RGB").save(out/"target-preview.png")
    manifest = {"width":w,"height":h,"tool":"pencil","width_px":1,"zoom_percent":100,
                "background":"white","batches":batches}
    (out/"manifest.json").write_text(json.dumps(manifest,indent=2), encoding="utf-8")
    return manifest

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("source")
    p.add_argument("output")
    p.add_argument("--max-side",type=int,default=96)
    p.add_argument("--colors",type=int,default=32)
    a=p.parse_args()
    m=build(a.source,a.output,a.max_side,a.colors)
    print(f"Planned {m['width']}x{m['height']} pixels; {len(m['batches'])} batches. Preview is for comparison only; do not import it into Paint.")

if __name__=="__main__":
    main()
