import json
from pathlib import Path
import tempfile
import unittest

from PIL import Image

from scripts.paint import validate
from scripts.pipeline import prepare
from scripts.reference import build
from scripts.repair import repair


class RasterTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.source = self.root / "source.png"

    def decode(self, directory):
        """Check action boundaries and reconstruct every touched cell exactly once."""
        m = json.loads((directory / "manifest.json").read_text())
        scale = (m["width"] - 1, m["height"] - 1)
        rows = [batch["row"] for batch in m["batches"]]
        self.assertEqual(rows, sorted(rows))
        painted = {}
        for batch in m["batches"]:
            color = tuple(batch["rgb"])
            self.assertEqual(batch["hex"], "#%02X%02X%02X" % color)
            self.assertNotEqual("plan" in batch, "file" in batch)
            plan = batch.get("plan") or json.loads((directory / batch["file"]).read_text())
            actions = validate(plan)
            self.assertEqual(batch["actions"], len(actions))
            for a in actions:
                x, y = (round(v * s) for v, s in zip(a["points"][0], scale))
                x2, y2 = (round(v * s) for v, s in zip(a["points"][-1], scale))
                self.assertEqual(batch["row"], y)
                if batch["tool"] == "rectangle-fill":
                    self.assertEqual(len(actions), 1)
                    self.assertEqual(a["op"], "drag")
                    self.assertGreaterEqual(min(x2 - x, y2 - y) + 1, m["min_block_pixels"])
                else:
                    self.assertEqual(batch["tool"], "pencil")
                    self.assertEqual(a["op"], "click" if x == x2 else "stroke")
                    self.assertEqual(y2, y)
                    self.assertLessEqual(x2 - x + 1, m["max_run_pixels"])
                for j in range(y, y2 + 1):
                    for i in range(x, x2 + 1):
                        self.assertNotIn((i, j), painted)
                        painted[i, j] = color
        return painted

    def test_mixed_blocks_stop_at_holes_and_earlier_rectangles(self):
        im = Image.new("RGB", (32, 24), (12, 34, 56))
        im.paste((200, 10, 10), (5, 3, 17, 15))
        im.putpixel((8, 8), (0, 0, 0))
        im.save(self.source)
        expected = {(x, y): im.getpixel((x, y)) for y in range(24) for x in range(32)}
        plan = self.root / "files"
        m = build(self.source, plan, colors=0, min_block=4, max_run=3)
        self.assertEqual(m["tool"], "mixed")
        self.assertEqual(self.decode(plan), expected)
        job = prepare(self.source, self.root / "job", colors=0, min_block=4, max_run=3, compact=True)
        compact = self.root / "job" / "reference-plan"
        self.assertEqual(self.decode(compact), expected)
        self.assertEqual({f.name for f in compact.iterdir()}, {"manifest.json", "target-preview.png"})
        for b in m["batches"]:
            b["plan"] = json.loads((plan / b.pop("file")).read_text())
        self.assertEqual(m, json.loads((compact / "manifest.json").read_text()))
        self.assertEqual(job["batches"], len(m["batches"]))
        self.assertEqual(job["native_actions"], sum(b["actions"] for b in m["batches"]))

    def test_rectangles_require_opt_in_and_one_drag_per_batch(self):
        image = Image.new("RGB", (24, 16), "red")
        image.paste("blue", (8, 0, 16, 16))
        image.save(self.source)
        pencil = build(self.source, self.root / "pencil", colors=0)
        self.assertEqual(pencil["tool"], "pencil")
        self.assertEqual(sum(b["actions"] for b in pencil["batches"]), 48)
        blocks = build(self.source, self.root / "blocks", colors=0, min_block=8)
        self.assertEqual(blocks["tool"], "rectangle-fill")
        self.assertEqual(len(blocks["batches"]), 3)
        self.assertEqual(self.decode(self.root / "blocks"), self.decode(self.root / "pencil"))

    def test_narrow_canvas_and_click_only_fallback(self):
        for size in [(1, 1), (1, 32), (512, 1)]:
            with self.subTest(size=size):
                Image.new("RGB", size, "red").save(self.source)
                dest = self.root / str(size)
                m = build(self.source, dest, max_side=512, min_block=2, max_run=1, compact=True)
                self.assertEqual(m["tool"], "pencil")
                self.assertLessEqual(max(b["actions"] for b in m["batches"]), 250)
                self.assertEqual(len(self.decode(dest)), size[0] * size[1])

    def test_repair_skips_good_pixels_respects_tolerance_and_caps_runs(self):
        target = Image.new("RGB", (24, 2), (10, 20, 30))
        target.save(self.source)
        actual = Image.new("RGB", target.size, (10, 20, 34))
        actual.putpixel((10, 0), (10, 20, 30))
        actual.putpixel((3, 1), (12, 20, 30))
        actual.save(self.root / "actual.png")
        expected = {(x, y): (10, 20, 30) for y in range(2) for x in range(24)
                    if (x, y) not in {(10, 0), (3, 1)}}
        for compact, limit in [(False, 8), (True, 1)]:
            dest = self.root / f"repairs-{limit}"
            m = repair(self.source, self.root / "actual.png", dest, 2, limit, compact)
            self.assertEqual(m["mismatched_pixels"], 46)
            self.assertEqual(m["match_fraction"], 1 - 46 / 48)
            self.assertAlmostEqual(m["mean_absolute_channel_error"], (46 * 4 + 2) / 144)
            self.assertEqual(self.decode(dest), expected)
            if compact:
                self.assertEqual(len(list(dest.iterdir())), 1)

    def test_invalid_options_leave_no_job_directory(self):
        Image.new("RGB", (8, 8)).save(self.source)
        out = self.root / "invalid"
        for options in ({"min_block": 1}, {"min_block": 65}, {"min_block": -1},
                        {"max_run": 0}, {"max_run": 33}, {"max_run": 1.5}):
            with self.subTest(options=options), self.assertRaises(ValueError):
                prepare(self.source, out, **options)
        with self.assertRaises(ValueError):
            repair(self.source, self.source, out, max_run=0)
        self.assertFalse(out.exists())


if __name__ == "__main__":
    unittest.main()
