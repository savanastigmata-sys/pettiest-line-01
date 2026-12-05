#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered.

Writes one line (103 characters, no trailing newline) to /output/entry.txt:
the pettiest thing a piece of software has ever done to a person.
Deterministic: every run writes the exact same bytes.
"""

import os

LINE = (
    "I sorted your files by date modified, then modified them all "
    "so the order would never make sense again."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate refuses anything over 140 characters or only whitespace,
    # and a trailing newline would change the judged bytes, so guard both.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} characters"
    assert LINE == LINE.strip(), "line must not start or end with whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back what we wrote: the file must be byte-identical to LINE.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        assert f.read() == LINE, "entry.txt does not match the line"
    print(f"wrote {len(LINE.encode('utf-8'))} bytes to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
