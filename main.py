"""Bounty entry: write the one-line excuse artifact to entry.txt.

Reads the output directory from MAKEFUN_OUTPUT_DIR (default "/output"),
creates it if needed, and writes the entry line byte-for-byte.
"""

import os
from pathlib import Path

LINE = (
    "I didn't overengineer it, I future-proofed it: the world might say hello back, "
    "and no print statement should face that without a rollback plan."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
