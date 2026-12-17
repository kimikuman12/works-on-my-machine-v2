#!/usr/bin/env python3
"""Write the one-line excuse entry to /output/entry.txt (or ./output/entry.txt)."""

import os
from pathlib import Path

ENTRY = (
    "It works on my machine — my machine is the only witness, and it refuses "
    "to testify: 47 undocumented env vars, a timezone stuck in 2019, and one "
    "dependency installed during a fever dream."
)


def output_path() -> Path:
    root_output = Path("/output")
    if root_output.is_dir() and os.access(root_output, os.W_OK):
        return root_output / "entry.txt"
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, f"entry must be 1-280 chars, got {len(ENTRY)}"
    assert "\n" not in ENTRY, "entry must be one line"
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
