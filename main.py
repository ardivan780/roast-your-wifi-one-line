#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi - entrypoint.

Copies the pre-written roast line (entry.txt, next to this file) to the
grader's output directory as entry.txt. Nothing else runs; nothing is
written into the repository.
"""

import os
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "r", encoding="utf-8") as f:
        text = f.read()
    stripped = text.strip()
    if not stripped or len(stripped) > 180:
        raise SystemExit("entry.txt must be 1-180 non-blank characters")
    if len(stripped.splitlines()) != 1:
        raise SystemExit("entry.txt must be exactly one line")
    out_dir = sys.argv[1] if len(sys.argv) > 1 else os.environ.get(
        "MAKEFUN_OUTPUT_DIR", "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(out_path, 0o644)
    # Round-trip check: the grader reads this file, so prove here that what
    # landed on disk is byte-for-byte the line we shipped.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise SystemExit("output entry.txt does not match entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
