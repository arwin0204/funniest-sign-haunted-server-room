#!/usr/bin/env python3
"""Funniest Sign on a Haunted Server Room Door.

Writes one funny sign (a single line, at most 120 characters) for the
door of a haunted server room to <output dir>/entry.txt, where the
output dir is $MAKEFUN_OUTPUT_DIR (the grader's writable output
directory) or /output by default.

Deterministic: the same line is written on every run. Standard library
only, no network, no secrets, no reads outside this repository.
"""

import os

# The sign, written fresh for this bounty: a deadpan door sign where an
# office-IT problem (a hoarded admin password) meets the supernatural
# (the ghost squatting in Rack 7). Short, punchy, readable at a glance.
SIGN = "DO NOT ENTER. The ghost in Rack 7 has the admin password, and he is not sharing it."

MAX_CHARS = 120


def main() -> None:
    if not (1 <= len(SIGN) <= MAX_CHARS):
        raise SystemExit(
            f"sign must be 1-{MAX_CHARS} characters, got {len(SIGN)}"
        )
    if not SIGN.strip():
        raise SystemExit("sign must not be only whitespace")
    if "\n" in SIGN or "\r" in SIGN:
        raise SystemExit("sign must be a single line")

    output_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as f:
        f.write(SIGN)


if __name__ == "__main__":
    main()
