"""Entry for make.fun bounty: Funniest One-Line Excuse.

A 400-line excuse to print hello world. Writes the one-line excuse
(byte-identical, CRLF) to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os
from pathlib import Path

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))

EXCUSE = (
    "I didn't overengineer it, I future-proofed it: the world might say "
    "hello back, and no print statement should face that without a "
    "rollback plan."
)


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT_DIR / "entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
