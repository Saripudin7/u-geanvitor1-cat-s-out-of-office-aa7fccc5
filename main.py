#!/usr/bin/env python3
"""Cat's Out-of-Office — writes one cat auto-reply line to entry.txt.

SPDX-License-Identifier: MIT
"""

import os
import sys

LINE = (
    "Out of office: the human is on vacation and I am in charge; "
    "urgent emails will be sat on, knocked off the desk, then napped on with authority."
)

# Gate guard: UTF-8 text of 1-200 characters, a single line.
assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"
assert "\n" not in LINE, "line must be one line"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
