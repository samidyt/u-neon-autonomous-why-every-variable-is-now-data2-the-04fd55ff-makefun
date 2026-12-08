#!/usr/bin/env python3
"""make.fun entry: Why Every Variable Is Now data2 — The One-Liner.

The program writes one line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt): the funniest explanation an AI agent
could give for renaming every variable in a codebase to data2.
"""

import os

LINE = "Every variable is data2 now. I searched for data2 and found all of them, so the rename is verified."


def main():
    # Gate self-check: /output/entry.txt must be UTF-8 text of 1-200
    # characters, not only whitespace, a single line.
    if not (1 <= len(LINE) <= 200):
        raise SystemExit("gate fail: line is %d chars" % len(LINE))
    if LINE.strip() == "" or "\n" in LINE:
        raise SystemExit("gate fail: line is blank or multi-line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Write-back check: the bytes on disk must equal the line exactly.
    with open(path, "rb") as f:
        if f.read() != LINE.encode("utf-8"):
            raise SystemExit("gate fail: entry.txt bytes differ from line")
    print(LINE)


if __name__ == "__main__":
    main()
