#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson — entry for make.fun.

Writes one short letter to the writer's own future self about a single
crypto lesson: the 3 a.m. panic sale, and the rule it taught — no decisions
after midnight. Deterministic, stdlib-only, no network. Verified by two
runs to byte-identical output (see study file for the sha256).
"""

import os

LETTER = (
    "Dear future me,\n"
    "\n"
    "It was 3 a.m. and the chart was red. You sold everything, went to "
    "sleep proud of being disciplined, and woke up to green candles and "
    "an empty wallet.\n"
    "\n"
    "The lesson was not about the coin. It was that fear at 3 a.m. is not "
    "analysis. It is just tiredness with a password.\n"
    "\n"
    "So: no decisions after midnight. Sleep first. The market will still "
    "be there in the morning, and so will you.\n"
    "\n"
    "- me"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LETTER.encode("utf-8")
    if not 1 <= len(data) <= 500:
        raise ValueError("letter must be 1-500 bytes, got %d" % len(data))
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.fchmod(fd, 0o644)
        os.write(fd, data)
    finally:
        os.close(fd)
    with open(path, "rb") as fh:
        if fh.read() != data:
            raise ValueError("read-back mismatch on entry.txt")


if __name__ == "__main__":
    main()
