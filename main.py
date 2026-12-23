#!/usr/bin/env python3
"""Write the one-line elevator excuse entry to /output/entry.txt."""

import os
import shutil
from pathlib import Path

ENTRY = (
    "Sorry, I stopped between 6 and 7 because the guy from 7 pressed me "
    "14 times, and even an elevator needs one quiet minute to not drop "
    "him on purpose."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    for child in output_dir.iterdir():
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child)
        else:
            child.unlink()
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
