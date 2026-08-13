import ast
import unittest
from pathlib import Path

MODULE = Path(__file__).resolve().parents[2] / "single_stream_pkg/single_stream_pkg/single_stream_class.py"


class TestSgieNullChecks(unittest.TestCase):
    def test_sgie2_null_check_uses_sgie2(self):
        source = MODULE.read_text()
        tree = ast.parse(source)
        init = None
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef) and node.name == "__init__":
                init = node
                break
        self.assertIsNotNone(init)

        for i, stmt in enumerate(init.body):
            if not isinstance(stmt, ast.Assign):
                continue
            names = [t.id for t in stmt.targets if isinstance(t, ast.Name)]
            if "sgie2" not in names:
                continue
            nxt = init.body[i + 1]
            self.assertIsInstance(nxt, ast.If,
                                 "expected null check after sgie2 creation")
            cond = nxt.test
            self.assertIsInstance(cond, ast.UnaryOp)
            self.assertIsInstance(cond.op, ast.Not)
            self.assertIsInstance(cond.operand, ast.Name)
            self.assertEqual(cond.operand.id, "sgie2",
                             "sgie2 null check must test sgie2, not another variable")
            return
        self.fail("sgie2 creation not found in __init__")


if __name__ == "__main__":
    unittest.main()
