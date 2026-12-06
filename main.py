"""Vibe Check entry: write one line naming the vibe of this codebase."""

import os
import sys

LINE = (
    "This code is a fossil dig: 550 attempt folders sit in sediment layers "
    "while one four-dollar bone gets its own little brass stand above the monitor."
)

DEFAULT_PATH = "/output/entry.txt"


def write_entry(path: str, text: str) -> None:
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def main() -> int:
    path = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_PATH
    write_entry(path, LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
