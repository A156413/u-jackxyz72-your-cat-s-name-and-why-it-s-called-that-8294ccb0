#!/usr/bin/env python3
"""Your Cat's Name and Why It's Called That: One Line.

Tax — because she moved in uninvited, takes a cut of everything
in the house, and audits the fridge every night.

Writes the single line to /output/entry.txt and prints it.
"""

import os
import sys

LINE = "Tax \u2014 because she moved in uninvited, takes a cut of everything in the house, and audits the fridge every night."


def check():
    """Validate the line without writing anything: single line, 1-280 chars."""
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars"
    assert LINE.strip() == LINE
    assert "\n" not in LINE and "\r" not in LINE
    print(f"OK: {len(LINE)} chars, single line")
    return 0


def main():
    # The gate wants 1-280 UTF-8 characters, not only whitespace.
    assert 1 <= len(LINE) <= 280 and LINE.strip() == LINE
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # The grader collects outputs as another user: keep it readable.
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--check":
        raise SystemExit(check())
    main()
