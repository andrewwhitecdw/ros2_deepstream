from pathlib import Path

def test_sgie2_null_check_uses_sgie2():
    """Regression test for the null-check typo after sgie2 creation."""
    src = (
        Path(__file__).parent.parent
        / "multi_stream_pkg"
        / "multi_stream_pkg"
        / "multi_stream_class.py"
    )
    lines = src.read_text().splitlines()
    for i, line in enumerate(lines):
        if 'Gst.ElementFactory.make("nvinfer", "secondary2-nvinference-engine")' in line:
            j = i + 1
            while j < len(lines) and not lines[j].strip():
                j += 1
            assert j < len(lines), "Missing null check after sgie2 creation"
            assert lines[j].strip() == "if not sgie2:", (
                f"sgie2 null check incorrectly references another variable: {lines[j]!r}"
            )
            return
