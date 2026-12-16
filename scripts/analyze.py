"""Analyze local images and recommend a native Paint redraw strategy."""
import argparse
import json
from PIL import Image, ImageOps, ImageFilter, ImageStat

PRESETS = {"draft": (96, 32), "balanced": (256, 96), "detail": (512, 256)}

def analyze_image(path):
    with Image.open(path) as source:
        im = ImageOps.exif_transpose(source).convert("RGBA")
        w, h = im.size
        im.thumbnail((256,256), Image.Resampling.LANCZOS)
        base = Image.new("RGBA", im.size, "white")
        base.alpha_composite(im)
        rgb = base.convert("RGB")
    gray = rgb.convert("L")
    edge = gray.filter(ImageFilter.FIND_EDGES)
    if min(edge.size) > 2:
        edge = edge.crop((1,1,edge.width-1,edge.height-1))
    edge_mean = ImageStat.Stat(edge).mean[0]
    coarse = rgb.quantize(colors=32, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    sw, sh = coarse.size
    pixels = coarse.load()
    runs = sum(1 for y in range(sh) for x in range(sw) if x == 0 or pixels[x,y] != pixels[x-1,y])
    density = runs / (sw * sh)
    # Image complexity, not a semantic face or object detector.
    score = min(1.0, 0.65 * density + 0.35 * min(edge_mean/50, 1))
    difficulty = "easy" if score < .16 else "medium" if score < .36 else "hard"
    palette = coarse.getpalette()
    colors = sorted(coarse.getcolors(), reverse=True)
    return {"width":w,"height":h,"aspect_ratio":round(w/h,5),
            "edge_mean":round(edge_mean,3),"run_density":round(density,4),
            "difficulty":difficulty,"complexity_score":round(score,4),
            "recommended_mode":"faithful" if difficulty == "easy" else "artistic",
            "dominant_colors":[{"rgb":palette[i*3:i*3+3],"fraction":round(n/(sw*sh),4)} for n,i in colors[:12]],
            "note":"Heuristic only; the agent must inspect faces, text and subject detail. Faithful mode is available at all levels."}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("image")
    a=p.parse_args()
    print(json.dumps(analyze_image(a.image),indent=2))

if __name__=="__main__":
    main()
