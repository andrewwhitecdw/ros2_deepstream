import ast
import unittest

SOURCE_PATH = "multi_stream_pkg/multi_stream_pkg/multi_stream_class.py"


class TestSgie2CreationGuard(unittest.TestCase):
    def test_sgie2_guard_uses_sgie2_variable(self):
        with open(SOURCE_PATH, "r") as f:
            tree = ast.parse(f.read())

        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef) and node.name == "__init__":
                for i, stmt in enumerate(node.body):
                    if (
                        isinstance(stmt, ast.Assign)
                        and len(stmt.targets) == 1
                        and isinstance(stmt.targets[0], ast.Name)
                        and stmt.targets[0].id == "sgie2"
                    ):
                        guard = node.body[i + 1]
                        self.assertIsInstance(guard, ast.If)
                        self.assertIsInstance(guard.test, ast.UnaryOp)
                        self.assertIsInstance(guard.test.op, ast.Not)
                        self.assertIsInstance(guard.test.operand, ast.Name)
                        self.assertEqual(guard.test.operand.id, "sgie2")
                        return
        self.fail("sgie2 creation guard not found")

