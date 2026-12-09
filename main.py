#!/usr/bin/env python3
"""ETH Tomorrow - sharpest price call (Akun 2).

Writes one short ETH call for the next trading day to
/output/entry.txt: a direction, a key catalyst, and one exact
invalidation price. Stdlib only; no network access.
"""

import os

ENTRY = (
    "ETH closes tomorrow at $1,398. "
    "The bounce off the $1,281 weekly low is dead: "
    "down 13.7% in seven days, rejected twice at $1,460, "
    "and the $1,408 low is about to break. "
    "Leveraged longs keep cutting risk. "
    "Wrong if ETH closes above $1,472."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
