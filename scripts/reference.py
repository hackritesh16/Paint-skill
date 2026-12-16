"""Plan top-to-bottom native Pencil strokes from a reference image."""
import argparse
import json
from pathlib import Path
from PIL import Image, ImageOps

def find_block(pixels, done, x, y, w, h, min_block):
    """Largest one-color, unpainted rectangle with top-left (x,y), or None."""
    color = pixels[x,y]
    width, best = w-x, None
    for row in range(y, h):
        n = 0
        while n < width and not done[row][x+n] and pixels[x+n,row] == color:
            n += 1
        width = n
        if width < min_block:
            break
        height = row-y+1
        if height >= min_block and (best is None or width*height > best[0]*best[1]):
            best = (width, height)
    return best

def build(source, output, max_side=96, colors=32, max_run=8, min_block=0):
    if not 8 <= max_side <= 512 or not (colors == 0 or 2 <= colors <= 256):
        raise ValueError("max_side must be 8–512; colors must be 0 (exact RGB) or 2–256")
    if not 1 <= max_run <= 32:
        raise ValueError("max_run must be 1–32 pixels")
    if not (min_block == 0 or 2 <= min_block <= 64):
        raise ValueError("min_block must be 0 (off) or 2–64 pixels")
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
    done = [[False]*w for _ in range(h)]
    for y in range(h):
        groups = {}
        x = 0
        while x < w:
            if done[y][x]:
                x += 1
                continue
            color = pixels[x,y]
            block = find_block(pixels,done,x,y,w,h,min_block) if min_block else None
            if block:
                bw,bh = block
                for row in range(y,y+bh):
                    done[row][x:x+bw] = [True]*bw
                action = {"op":"drag","points":[point(x,y),point(x+bw-1,y+bh-1)]}
                groups.setdefault(("rectangle-fill",color),[]).append(action)
                x += bw
                continue
            end = x
            while end+1 < w and end-x+1 < max_run and not done[y][end+1] and pixels[end+1,y] == color:
                end += 1
            points = [point(x,y)]
            if end != x:
                points.append(point(end,y))
            groups.setdefault(("pencil",color),[]).append({"op":"click" if x==end else "stroke","points":points})
            x = end+1
        for (tool,color), actions in groups.items():
            for start in range(0,len(actions),250):
                batch = actions[start:start+250]
                name = f"batch-{len(batches)+1:06d}.json"
                (out/name).write_text(json.dumps({"actions":batch},separators=(",",":")),encoding="utf-8")
                batches.append({"file":name,"row":y,"tool":tool,"rgb":list(color),"hex":"#"+"".join(f"{v:02X}" for v in color),"actions":len(batch)})
    target.save(out/"target-preview.png")
    manifest={"width":w,"height":h,"tool":"pencil","width_px":1,"zoom_percent":100,
              "background":"white","scan_order":"top-to-bottom, color grouped within each row",
              "max_run_pixels":max_run,"min_block_pixels":min_block,"palette_mode":"exact-resampled-rgb" if colors==0 else "quantized",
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
    p.add_argument("--min-block",type=int,default=0,help="fill one-color blocks at least this wide and tall with a filled rectangle; 0 is off")
    a=p.parse_args()
    m=build(a.source,a.output,a.max_side,a.colors,a.max_run,a.min_block)
    print(f"Planned {m['width']}x{m['height']} pixels; {len(m['batches'])} row-ordered batches. Preview is for comparison only.")

if __name__=="__main__":
    main()
