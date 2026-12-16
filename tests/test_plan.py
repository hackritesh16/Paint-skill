import importlib.util
from pathlib import Path
import unittest
spec = importlib.util.spec_from_file_location("paint", Path(__file__).resolve().parents[1]/"scripts"/"paint.py")
paint = importlib.util.module_from_spec(spec)
spec.loader.exec_module(paint)
class PlanTests(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(len(paint.validate({"actions":[{"op":"click","points":[[0.5,0.5]]}]})),1)
    def test_invalid(self):
        for point in [[-1,0],[0,2],[True,0],[float("nan"),0]]:
            with self.assertRaises(ValueError):
                paint.validate({"actions":[{"op":"click","points":[point]}]})
    def test_no_arbitrary_command(self):
        with self.assertRaises(ValueError):
            paint.validate({"actions":[{"op":"shell","points":[[0,0]]}]})
if __name__ == "__main__":
    unittest.main()
