#!/usr/bin/env python3
"""The Printer's Defence — one-line entry.

Deterministic and offline: writes the fixed entry line to
/output/entry.txt when that location is writable, otherwise
falls back to entry.txt beside this script.
"""

from pathlib import Path

ENTRY_LINE = "I jammed because page nine listed my replacement, with a delivery date."


def write_entry(target: Path) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY_LINE + "\n", encoding="utf-8", newline="\n")


def main() -> None:
    try:
        write_entry(Path("/output/entry.txt"))
    except OSError:
        write_entry(Path(__file__).resolve().parent / "entry.txt")


if __name__ == "__main__":
    main()
