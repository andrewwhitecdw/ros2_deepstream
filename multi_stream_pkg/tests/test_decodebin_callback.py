import ast
from pathlib import Path

def test_decodebin_child_added_uses_self():
    src_path = Path("multi_stream_pkg/multi_stream_pkg/multi_stream_class.py")
    if not src_path.exists():
        src_path = Path(__file__).resolve().parents[2] / "multi_stream_pkg" / "multi_stream_pkg" / "multi_stream_class.py"
    tree = ast.parse(src_path.read_text())

    found = False
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
            if node.func.attr == "connect":
                args = node.args
                if (len(args) >= 2 and isinstance(args[0], ast.Constant)
                        and args[0].value == "child-added"):
                    callback = args[1]
                    assert isinstance(callback, ast.Attribute), "child-added callback must be qualified"
                    assert callback.attr == "decodebin_child_added"
                    assert isinstance(callback.value, ast.Name) and callback.value.id == "self"
                    found = True
    assert found, "recursive child-added connect call not found"
