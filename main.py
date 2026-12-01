#!/usr/bin/env python3
"""Entry generator: The Dinner Table Argument Line.

Writes the exact entry text to entry.txt in MAKEFUN_OUTPUT_DIR
(fallback /output). Stdlib only, no network, no clock, no local
module imports, no Pillow, no fonts.
"""

import os

ENTRY = (
    "A steak that needs sauce has already failed, and the sauce "
    "deserves the applause, not the cook."
)

# Output path: honour the harness-provided directory when present, so
# the kit runner and the grading sandbox both receive entry.txt in
# the directory they read; fall back to /output for a local run.
OUTPUT_FILE = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")


def main():
    # Gate: entry must be a single sentence of 1-180 characters, no
    # trailing newline. Length is checked before any file is written
    # so a bad entry fails loudly instead of producing bad output.
    if not 1 <= len(ENTRY) <= 180:
        raise SystemExit("entry length out of gate: %d chars" % len(ENTRY))
    if ENTRY.strip() != ENTRY or "\n" in ENTRY:
        raise SystemExit("entry must be a single clean line")
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    if len(ENTRY.split()) > 25:
        raise SystemExit("entry must be at most 25 words")
    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
