#!/usr/bin/env python3
"""Write a cat's out-of-office auto-reply to entry.txt."""

import os
from pathlib import Path

LINE = (
    "I'm out of office. I won't be checking messages. "
    "I'll be confirming the food bowl is empty, "
    "then deciding I wanted the other bowl. "
    "Do not reply; I can't read."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
