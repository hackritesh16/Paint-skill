import json
import tempfile
import unittest
from pathlib import Path
from PIL import Image
from scripts.analyze import analyze_image
from scripts.pipeline import prepare
from scripts.paint import validate
from scripts.repair import repair

class ImageTests(unittest.TestCase):
    def test_flat_image(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"flat.png"
            Image.new("RGB",(24,16),(20,40,60)).save(p)
            self.assertEqual(analyze_image(p)["difficulty"],"easy")
            j=prepare(p,Path(d)/"job",quality="draft")
            root=Path(d)/"job"/"reference-plan"
            manifest=json.loads((root/"manifest.json").read_text())
            self.assertEqual(j["canvas"],{"width":24,"height":16})
            for b in manifest["batches"]:
                validate(json.loads((root/b["file"]).read_text()))
            self.assertGreater(j["native_actions"],0)
    def test_repair(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)
            target=Image.new("RGB",(8,8),"white")
            target.save(p/"target.png")
            actual=target.copy()
            actual.putpixel((4,5),(0,0,0))
            actual.save(p/"actual.png")
            m=repair(p/"target.png",p/"actual.png",p/"fix")
            self.assertEqual(m["mismatched_pixels"],1)
            self.assertEqual(m["batches"][0]["rgb"],[255,255,255])
            self.assertEqual(m["match_fraction"],63/64)
    def test_same(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)
            Image.new("RGB",(8,8),"red").save(p/"same.png")
            m=repair(p/"same.png",p/"same.png",p/"fix")
            self.assertEqual(m["batches"],[])
            self.assertEqual(m["match_fraction"],1)
    def test_raster_order_and_exact_rgb(self):
        from scripts.reference import build
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)
            im=Image.new("RGB",(20,3),(12,34,56))
            im.putpixel((3,0),(19,28,37))
            im.putpixel((7,1),(90,80,70))
            im.save(p/"source.png")
            m=build(p/"source.png",p/"plan",max_side=20,colors=0,max_run=4)
            rows=[b["row"] for b in m["batches"]]
            self.assertEqual(rows,sorted(rows))
            result=Image.new("RGB",im.size)
            for b in m["batches"]:
                actions=validate(json.loads((p/"plan"/b["file"]).read_text()))
                for a in actions:
                    x1,y1=[round(v*s) for v,s in zip(a["points"][0],(19,2))]
                    x2,y2=[round(v*s) for v,s in zip(a["points"][-1],(19,2))]
                    self.assertEqual(y1,y2)
                    self.assertEqual(y1,b["row"])
                    self.assertLessEqual(x2-x1+1,4)
                    for x in range(x1,x2+1):
                        result.putpixel((x,y1),tuple(b["rgb"]))
            self.assertEqual(result.tobytes(),im.tobytes())
    def test_block_fill_is_exact(self):
        from scripts.reference import build
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)
            im=Image.new("RGB",(32,24),(12,34,56))
            im.paste((200,10,10),(5,3,17,15))
            im.putpixel((8,8),(0,0,0))
            im.save(p/"source.png")
            m=build(p/"source.png",p/"plan",max_side=32,colors=0,min_block=4)
            result=Image.new("RGB",im.size)
            painted=0
            for b in m["batches"]:
                for a in validate(json.loads((p/"plan"/b["file"]).read_text())):
                    x1,y1=[round(v*s) for v,s in zip(a["points"][0],(31,23))]
                    x2,y2=[round(v*s) for v,s in zip(a["points"][-1],(31,23))]
                    result.paste(tuple(b["rgb"]),(x1,y1,x2+1,y2+1))
                    painted+=(x2-x1+1)*(y2-y1+1)
            self.assertEqual(result.tobytes(),im.tobytes())
            self.assertEqual(painted,32*24)
            self.assertIn("rectangle-fill",[b["tool"] for b in m["batches"]])
if __name__=="__main__":
    unittest.main()
