import ast
import pathlib
import unittest

SOURCE = pathlib.Path(__file__).resolve().parent.parent / "multi_stream_pkg" / "multi_stream_pkg" / "multi_stream_class.py"


class TestDrawBoundingBoxesFix(unittest.TestCase):
    def test_method_has_self_and_is_called_via_self(self):
        tree = ast.parse(SOURCE.read_text())
        cls = next(
            node for node in ast.walk(tree)
            if isinstance(node, ast.ClassDef) and node.name == "InferencePublisher"
        )
        method = next(
            node for node in cls.body
            if isinstance(node, ast.FunctionDef) and node.name == "draw_bounding_boxes"
        )
        self.assertEqual([arg.arg for arg in method.args.args][:1], ["self"])

        probe = next(
            node for node in cls.body
            if isinstance(node, ast.FunctionDef)
            and node.name == "tiler_sink_pad_buffer_probe"
        )
        calls = [node for node in ast.walk(probe) if isinstance(node, ast.Call)]
        target = next(
            node for node in calls
            if isinstance(node.func, ast.Attribute)
            and node.func.attr == "draw_bounding_boxes"
        )
        self.assertIsInstance(target.func.value, ast.Name)
