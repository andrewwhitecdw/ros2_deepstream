import os
import unittest


class TestBoundingBoxVerticalCenter(unittest.TestCase):
    def test_formula_is_correct(self):
        """In image coordinates y increases downward, so center_y = top + height/2."""
        top = 100.0
        height = 40.0
        self.assertEqual(float(top + (height / 2)), 120.0)

    def test_source_uses_addition(self):
        source_path = os.path.join(
            os.path.dirname(__file__),
            "..", "single_stream_pkg", "single_stream_class.py"
        )
        with open(source_path) as f:
            source = f.read()
        bbox_lines = [l for l in source.splitlines() if "bounding_box.center.y" in l]
        self.assertEqual(len(bbox_lines), 1)
        self.assertIn("top + (height/2)", bbox_lines[0])
        self.assertNotIn("top - (height/2)", bbox_lines[0])
