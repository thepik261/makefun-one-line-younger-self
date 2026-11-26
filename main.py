#!/usr/bin/env python3
"""One Line to Your Younger Self — make.fun bounty entry.

Writes a single line, in English, of at most 200 characters, to
/output/entry.txt. Pure Python standard library, deterministic.
"""

import os
import sys

LINE = (
    "Kid, the girl in third period who laughs at your jokes isn't "
    "laughing at you \u2014 ask her name now, because twenty years "
    "from now you'll still hear her laugh and still not know her name."
)


def main() -> int:
    line = LINE.strip()
    if not line or len(line) > 200:
        print("error: line must be 1-200 characters", file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
