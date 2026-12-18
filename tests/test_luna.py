import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import Mock, patch

from PIL import Image

from scripts import luna, paint
from scripts.pipeline import prepare
from scripts.reference import build


def inspect_batches(*args, **kwargs):
    with redirect_stdout(io.StringIO()) as output:
        luna.show(*args, **kwargs)
    return json.loads(output.getvalue())


class LunaTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.path = self.root / "manifest.json"
        self.actions = [{"op": "click", "points": [[0, 1]]}]
        self.batch = {"rgb": [12, 34, 56], "row": 1, "actions": 1,
                      "plan": {"actions": self.actions}}
        self.manifest = {"width": 1, "height": 2, "tool": "pencil", "batches": [self.batch]}
        self.save()

    def save(self):
        self.path.write_text(json.dumps(self.manifest), encoding="utf-8")

    def test_compact_swatch_example(self):
        # A flat design with a single-pixel diagonal crossing the inner block.
        src = self.root / "swatches.png"
        im = Image.new("RGB", (96, 96), "#24454A")
        im.paste("#F38438", (12, 24, 84, 72))
        im.paste("#FFE6BC", (28, 34, 68, 62))
        for x in range(36, 60):
            im.putpixel((x, x), (21, 47, 53))
        im.save(src)
        counts = []
        for minimum in (0, 4):
            folder = self.root / f"job-{minimum}"
            job = prepare(src, folder, quality="draft", colors=0, compact=True, min_block=minimum)
            counts.append(job["native_actions"])
            painted = {}
            for n in range(1, job["batches"] + 1, 32):
                preview = inspect_batches(folder / job["manifest"], n, count=32)
                for step in preview["steps"]:
                    for action in step["actions_px"]:
                        x1, y1 = action["points"][0]
                        x2, y2 = action["points"][-1]
                        for y in range(y1, y2 + 1):
                            for x in range(x1, x2 + 1):
                                self.assertNotIn((x, y), painted)
                                painted[x, y] = tuple(step["rgb"])
                                self.assertEqual(painted[x, y], im.getpixel((x, y)))
            self.assertEqual(len(painted), 96 * 96)
        self.assertLess(counts[1], counts[0])

    @patch.object(paint, "desktop", side_effect=AssertionError("Unexpected mouse access"))
    def test_preview_legacy_manifest_and_resume(self, _):
        src = self.root / "source.png"
        Image.new("RGB", (9, 2), (12, 34, 56)).save(src)
        m = build(src, self.root / "plan", colors=0)
        for batch in m["batches"]:
            batch.pop("tool", None)
        self.path = self.root / "plan" / "manifest.json"
        self.manifest = m
        self.save()
        data = inspect_batches(self.path, batch=2, count=4)
        self.assertEqual(data["total_batches"], 2)
        self.assertEqual(len(data["steps"]), 1)
        step = data["steps"][0]
        self.assertEqual((step["batch"], step["tool"], step["hex"]), (2, "pencil", "#0C2238"))
        self.assertEqual(step["actions_px"], [
            {"op": "stroke", "points": [[0, 1], [7, 1]]},
            {"op": "click", "points": [[8, 1]]},
        ])

    @patch.object(paint, "draw")
    def test_explicit_single_batch(self, draw):
        data = inspect_batches(self.path, batch=1, draw=True)
        self.assertEqual(data["steps"][0]["actions_px"][0]["points"], [[0, 1]])
        draw.assert_called_once_with(self.actions, canvas_size=(1, 2))

    @patch.object(paint, "draw")
    def test_empty_repairs_and_invalid_ranges(self, draw):
        for batch, count in ((None, 1), (0, 1), (2, 1), (1, 2)):
            with self.assertRaises(ValueError):
                luna.show(self.path, batch, count, draw=True)
        self.manifest["batches"] = []
        self.save()
        self.assertEqual(inspect_batches(self.path)["steps"], [])
        with self.assertRaises(ValueError):
            luna.show(self.path, batch=1, draw=True)
        draw.assert_not_called()

    @patch.object(paint, "draw")
    def test_reject_unsafe_and_inconsistent_batches(self, draw):
        for change in ({"row": 0}, {"actions": 2}, {"tool": "shell"}, {"rgb": [-1, 2, 3]},
                       {"tool": "rectangle-fill"}, {"file": "second.json"},
                       {"plan": {"actions": [{"op": "shell", "points": [[0, 1]]}]}}):
            self.manifest["batches"] = [self.batch | change]
            self.save()
            with self.assertRaises(ValueError):
                luna.show(self.path, batch=1, draw=True)
        self.batch.pop("plan")
        self.batch["file"] = "../outside.json"
        self.manifest["batches"] = [self.batch]
        self.save()
        with self.assertRaisesRegex(ValueError, "beside the manifest"):
            luna.show(self.path, batch=1, draw=True)
        draw.assert_not_called()


class RunnerTests(unittest.TestCase):
    def setUp(self):
        self.pg = Mock()
        self.pg.size.return_value = (640, 480)
        self.win = {"bounds": [0, 0, 640, 480]}
        self.cal = {"a": [30, 100], "b": [39, 104], "window": self.win}
        self.click = [{"op": "click", "points": [[1, 1]]}]

    def test_calibration_mismatch_prevents_first_move(self):
        with self.assertRaisesRegex(ValueError, "Calibration"):
            paint.run(self.pg, lambda: self.win, self.cal, self.click, canvas_size=(11, 5))
        self.pg.moveTo.assert_not_called()

    def test_focus_change_stops_before_click(self):
        window = Mock(side_effect=[self.win, self.win, {}])
        with self.assertRaises(RuntimeError):
            paint.run(self.pg, window, self.cal, self.click, canvas_size=(10, 5))
        self.pg.moveTo.assert_called_once_with(39, 104)
        self.pg.click.assert_not_called()

    def test_pointer_change_stops_before_click(self):
        self.pg.position.return_value = (40, 104)
        with self.assertRaisesRegex(RuntimeError, "Pointer moved"):
            paint.run(self.pg, lambda: self.win, self.cal, self.click)
        self.pg.click.assert_not_called()

    def test_release_mouse_if_focus_lost_mid_drag(self):
        actions = [{"op": "drag", "points": [[0, 0], [1, 1]]}]
        self.pg.position.return_value = (30, 100)
        window = Mock(side_effect=[self.win, self.win, self.win, {}])
        with patch.object(paint.ctypes, "windll", create=True) as dll:
            with self.assertRaises(RuntimeError):
                paint.run(self.pg, window, self.cal, actions)
            self.pg.mouseDown.assert_called_once()
            dll.user32.mouse_event.assert_called_once_with(0x0004, 0, 0, 0, 0)
