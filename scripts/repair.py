"""Compare an exact-size canvas screenshot against a quantized target and plan native pencil repairs."""
import argparse
import json
from pathlib import Path
from PIL import Image

def repair(target, actual, output, tolerance=0):
    if not 0 <= tolerance <= 255:
        raise ValueError("Tolerance must be 0–255")
    with Image.open(target) as t, Image.open(actual) as a:
        t=t.convert("RGB")
        a=a.convert("RGB")
    if t.size!=a.size:
        raise ValueError("Canvas screenshot must match target pixel dimensions; recalibrate instead of resampling")
    w,h=t.size
    tp,ap=t.load(),a.load()
    groups={}
    bad=0
    error=0
    def delta(x,y):
        return sum(abs(u-v) for u,v in zip(tp[x,y],ap[x,y]))
    def wrong(x,y):
        return max(abs(u-v) for u,v in zip(tp[x,y],ap[x,y]))>tolerance
    def point(x,y):
        return [x/max(1,w-1),y/max(1,h-1)]
    for y in range(h):
        x=0
        while x<w:
            error+=delta(x,y)
            if not wrong(x,y):
                x+=1
                continue
            color=tp[x,y]
            end=x
            while end+1<w and tp[end+1,y]==color and wrong(end+1,y):
                end+=1
                error+=delta(end,y)
            bad+=end-x+1
            points=[point(x,y)]
            if end>x:
                points.append(point(end,y))
            groups.setdefault(color,[]).append({"op":"click" if x==end else "stroke","points":points})
            x=end+1
    out=Path(output)
    out.mkdir(parents=True,exist_ok=False)
    batches=[]
    for color,actions in sorted(groups.items()):
        for start in range(0,len(actions),250):
            name=f"repair-{len(batches)+1:05d}.json"
            chunk=actions[start:start+250]
            (out/name).write_text(json.dumps({"actions":chunk}),encoding="utf-8")
            batches.append({"file":name,"rgb":list(color),"actions":len(chunk)})
    result={"width":w,"height":h,"tolerance":tolerance,"mismatched_pixels":bad,
            "match_fraction":1-bad/(w*h),"mean_absolute_channel_error":error/(w*h*3),
            "batches":batches,"tool":"pencil","width_px":1}
    (out/"manifest.json").write_text(json.dumps(result,indent=2),encoding="utf-8")
    return result

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("target")
    p.add_argument("actual")
    p.add_argument("output")
    p.add_argument("--tolerance",type=int,default=0)
    a=p.parse_args()
    print(json.dumps(repair(a.target,a.actual,a.output,a.tolerance),indent=2))

if __name__=="__main__":
    main()
