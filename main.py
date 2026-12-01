#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope -- make.fun entry.

Writes the horoscope line to /output/entry.txt (program/v1 harness).
Standard library only; deterministic; no network access.

Revision: added MAX_CHARS limit with validate(), plus a --self-check
CLI mode that prints the entry and its counts without writing a file.
"""

import os
import sys

MAX_CHARS = 159

ENTRY = "This week, Saturn enters your standup: you will finally say 'no blockers' \u2014 and mean it, because the blocker quit on Monday."


def validate(entry):
    """Check the entry against the competition's length/format rules."""
    if not entry or not entry.strip():
        raise SystemExit("error: entry is empty or whitespace-only")
    if len(entry) > MAX_CHARS:
        raise SystemExit(
            "error: entry is %d characters, over the %d-character limit"
            % (len(entry), MAX_CHARS)
        )
    if entry != entry.rstrip():
        raise SystemExit(
            "error: entry ends with trailing newline/whitespace"
        )
    return True


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if "--self-check" in argv:
        entry_bytes = ENTRY.encode("utf-8")
        print(ENTRY)
        print("chars: %d" % len(ENTRY))
        print("bytes: %d" % len(entry_bytes))
        return 0
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
