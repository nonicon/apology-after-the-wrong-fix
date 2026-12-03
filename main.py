#!/usr/bin/env python3
"""The Apology After the Wrong Fix.

Writes one line - an apology from an AI agent that confidently fixed the
wrong bug - to $OUTPUT_DIR/entry.txt (default /output/entry.txt).

The entry is a single self-contained line, written to be read aloud. The
joke turns on the agent's own misplaced confidence: so certain it had fixed
the bug, it polished the bug report instead, while the crash carried on
untouched.

Standard library only. No network, no secrets, no input files: the line
is embedded below as a constant, so the program is fully self-contained.
"""

import os
import sys

# The entry line. One sentence, 163 characters, well inside the gate's
# 1-200 character limit. Kept as a constant so the program needs nothing
# outside its own repository to run.
ENTRY = (
    "I'm sorry \u2014 I was so sure I'd fixed the bug that I fixed the bug "
    "report instead: clearer title, better repro steps, and the crash is "
    "still there, frankly thriving."
)


def main() -> int:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    # The gate requires UTF-8 text of 1 to 200 characters, not only
    # whitespace. Guard it here so a bad edit fails loudly instead of
    # shipping an invalid entry.
    text = ENTRY.strip()
    if not 1 <= len(text) <= 200:
        print(
            f"entry is {len(text)} characters; the gate allows 1-200",
            file=sys.stderr,
        )
        return 1
    if not text:
        print("entry is blank", file=sys.stderr)
        return 1

    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")

    print(f"wrote {path} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
