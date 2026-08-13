import pathlib
import re

SOURCE = pathlib.Path(__file__).resolve().parents[1] / "multi_stream_pkg" / "multi_stream_pkg" / "multi_stream_class.py"


def test_creation_checks_reference_correct_variable():
    """Each nvinfer element's guard must inspect the variable it just created."""
    text = SOURCE.read_text()

    elements = [
        ("pgie", "primary-inference1"),
        ("sgie1", "secondary1-nvinference-engine"),
        ("sgie2", "secondary2-nvinference-engine"),
        ("sgie3", "secondary3-nvinference-engine"),
        ("pgie2", "primary-inference2"),
    ]

    for var, name in elements:
        pattern = rf'{var} = Gst\.ElementFactory\.make\("nvinfer", "{name}"\)\n\s+if not {var}:'
        assert re.search(pattern, text), (
            f"Creation check for {var} ('{name}') does not reference {var}"
