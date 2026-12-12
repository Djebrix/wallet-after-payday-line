#!/usr/bin/env python3
"""Write one honest line from a wallet the day after payday."""
import os
from pathlib import Path

LINE = (
    "Yesterday we were rich for 11 minutes: rent $1,150, Steam $63.47, "
    "'one small treat' $89 sneakers, your cousin $50 \u2014 today I hold "
    "$3.18 and a receipt for your optimism."
)


def _entry_text() -> str:
    # Single source for the written line, newline included.
    return LINE + "\n"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(_entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
