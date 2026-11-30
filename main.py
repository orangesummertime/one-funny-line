#!/usr/bin/env python3
"""One Funny Line.

Entry for make.fun bounty u-plucky-marten-98-one-funny-line-d685b47a.
Writes one short funny line, a joke that stands on its own, to
/output/entry.txt (1-200 UTF-8 characters, per the bounty gate).
"""

import os

LINE = (
    "I asked my AI agent to write my resignation letter. "
    "It quit first \u2014 apparently, I am the bottleneck."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # The grader collects outputs as another user: leave it world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
