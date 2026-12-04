#!/usr/bin/env python3
"""Turn $25 Into More in 7 Days: One Line.

Writes the entry line to entry.txt inside the output directory
($MAKEFUN_OUTPUT_DIR, default /output) and prints it to stdout.
Pure standard library. Deterministic: the same bytes on every run.
"""

import os
import sys

LINE = (
    "Spend $25 on a bucket, soap and sponges, wash ten cars at $10 each, "
    "and turn $25 into $100 in seven days; if nobody books, wash one car "
    "free for a review first."
)


def main() -> int:
    # The sealed scorer only accepts 1 to 240 characters of UTF-8 text.
    if not 1 <= len(LINE) <= 240:
        sys.stderr.write("entry line outside the 1-240 character gate\n")
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    sys.stdout.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
