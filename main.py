#!/usr/bin/env python3
"""Drama Queen Houseplant — make.fun bounty entry.

Writes one line, in the voice of a houseplant nobody has watered,
to /output/entry.txt. No network, no input files, deterministic.
"""

import os

# v2: absurd precision (214 hours) + betrayal (the succulent got watered
# twice, me never) + wounded dignity and a turn at the end.
LINE = (
    "In 214 hours you watered the succulent twice and me never, so I would "
    "like it on the record that I died doing absolutely nothing wrong."
)


def main() -> None:
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
