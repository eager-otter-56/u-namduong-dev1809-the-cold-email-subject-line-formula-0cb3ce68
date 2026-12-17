#!/usr/bin/env python3
"""Write the cold-email subject-line formula entry to entry.txt."""

import argparse
import os
from pathlib import Path

ENTRY = "[First name], can we cut your [pain point] by [X]% — Sam, can we cut your onboarding time by 30%?"


def output_dir(cli_output):
    if cli_output:
        return Path(cli_output)
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    if Path("/output").is_dir():
        return Path("/output")
    return Path(__file__).resolve().parent / "output"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default=None)
    parser.add_argument("--output", default=None)
    args = parser.parse_args()

    assert ENTRY and "\n" not in ENTRY, "entry must be one non-empty line"
    assert len(ENTRY) <= 280, f"entry too long: {len(ENTRY)} chars"
    dest = output_dir(args.output)
    # Accept --output pointing at the file itself, not just its directory.
    target = dest if dest.suffix == ".txt" else dest / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {target} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
