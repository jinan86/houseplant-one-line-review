#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You — make.fun entry.

Writes a single line to /output/entry.txt: the one-line performance
review a houseplant would write about its human caretaker, in the
plant's own voice. Stdlib only, no network, deterministic output.
"""

import os

LINE = (
    "Performance review of my human: floods me on Sundays, forgets me "
    "by Tuesday, then Googles 'why is my plant dying' while clutching "
    "the watering can."
)


def main() -> None:
    if not 1 <= len(LINE) <= 199:
        raise ValueError(f"line length {len(LINE)} outside 1-199 characters")
    if not LINE.strip():
        raise ValueError("line must not be only whitespace")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back and verify the written file matches the validated line.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise ValueError("written file does not match validated line")


if __name__ == "__main__":
    main()
