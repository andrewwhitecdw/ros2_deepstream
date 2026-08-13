import os
from pathlib import Path

CONFIG_PATH = Path(__file__).resolve().parent.parent / "config_files" / "dstest2_sgie1_config.txt"


def test_no_duplicate_keys_in_property_section():
    """Ensure the sgie1 config [property] section contains no duplicate keys."""
    assert CONFIG_PATH.exists(), f"Config file not found: {CONFIG_PATH}"
    seen_keys = {}
    current_section = None

    with CONFIG_PATH.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if line.startswith("[") and line.endswith("]"):
                current_section = line[1:-1].strip()
                if current_section not in seen_keys:
                    seen_keys[current_section] = set()
                continue
            if "=" not in line:
                continue
            key = line.split("=", 1)[0].strip()
            assert key not in seen_keys[current_section], (
                f"Duplicate key '{key}' in section [{current_section}] of {CONFIG_PATH}"
            )
