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
if __name__=="__main__":
    unittest.main()
