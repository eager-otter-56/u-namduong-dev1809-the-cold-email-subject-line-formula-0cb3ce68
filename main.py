#!/usr/bin/env python3
"""The Cold-Email Subject Line Formula - make.fun text micro entry.

Writes the exact entry text to entry.txt in the output directory.
Output directory resolution, in order:
  1. --output DIR argument
  2. MAKEFUN_OUTPUT_DIR environment variable
  3. /output (competition default)
"""
import argparse
import os
import sys
from pathlib import Path

ENTRY = '[First name], can we cut your [pain point] by [X]% — Sam, can we cut your onboarding time by 30%?'
MAX_CHARS = 280
MAX_WORDS = 40  # gate: strictly fewer than 40 words


def resolve_output_path(cli_value):
    """Return the entry.txt path for a dir- or file-style output target.

    Some runners pass a directory, others pass the file itself; accept both
    so a file-style --output does not create a directory named entry.txt.
    """
    raw = cli_value or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    target = Path(raw)
    if target.suffix == ".txt":
        return target
    return target / "entry.txt"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", default=None,
                        help="output directory or entry.txt path (overrides MAKEFUN_OUTPUT_DIR)")
    parser.add_argument("--input", default=None,
                        help="accepted for starter-contract compatibility; unused")
    args = parser.parse_args(argv)

    # Gate checks before writing anything.
    if not ENTRY.strip():
        print("error: entry text is empty", file=sys.stderr)
        return 1
    if len(ENTRY) > MAX_CHARS:
        print(f"error: entry is {len(ENTRY)} chars, limit {MAX_CHARS}", file=sys.stderr)
        return 1
    words = len(ENTRY.split())
    if words >= MAX_WORDS:
        print(f"error: entry is {words} words, must be < {MAX_WORDS}", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("error: entry must be a single line", file=sys.stderr)
        return 1

    out_path = resolve_output_path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(ENTRY, encoding="utf-8")
    # Read back and verify: a truncated or re-encoded write must fail loudly
    # here rather than silently ship a corrupted entry.
    if out_path.read_text(encoding="utf-8") != ENTRY:
        print(f"error: readback mismatch at {out_path}", file=sys.stderr)
        return 1
    print(f"wrote {out_path} ({len(ENTRY)} chars, {words} words)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
