#!/usr/bin/env python3
"""Write the alarm clock's strike excuse to make.fun's output file."""

import os
from pathlib import Path


# Keep this sentence exact; write_entry adds one trailing newline to the file.
SENTENCE = "I went on strike because my grandmother is about to give birth to my dad."
# The output file is always entry.txt; the environment variable can change its directory.
OUTPUT_FILENAME = "entry.txt"
OUTPUT_ENV_VAR = "MAKEFUN_OUTPUT_DIR"
DEFAULT_OUTPUT_DIR = "/output"


def write_entry(output_dir: Path) -> Path:
    """Write the one sentence to ``entry.txt`` and return its path."""
    # Create missing parent directories so the file write can succeed.
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / OUTPUT_FILENAME
    output_path.write_text(f"{SENTENCE}\n", encoding="utf-8")
    return output_path


def main() -> None:
    # Use the configured output directory, falling back to make.fun's default.
    output_dir = Path(os.environ.get(OUTPUT_ENV_VAR, DEFAULT_OUTPUT_DIR))
    write_entry(output_dir)


if __name__ == "__main__":
    main()
