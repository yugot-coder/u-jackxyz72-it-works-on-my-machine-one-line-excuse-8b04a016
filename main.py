#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse — make.fun entry.

Writes one excuse line to /output/entry.txt.
Standard library only; deterministic output.
"""

import os

LINE = (
    "It works on my machine: it's running last Tuesday's build, "
    "my .env has the undocumented FEATURE_X=please, and the demo "
    "only dies when the CEO double-clicks Pay at 9:04 a.m."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
