#!/usr/bin/env python3
"""Best Excuse Wins — make.fun bounty entry.

Writes one original, single-sentence excuse for missing a deadline
to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).

Stdlib only, no network, fully deterministic.
"""

import os

EXCUSE = (
    "I finished it at 8:55, then my toddler locked me in the bathroom "
    "with the only charger, and he only negotiates in biscuits."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
