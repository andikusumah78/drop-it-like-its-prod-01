#!/usr/bin/env python3
"""Drop It Like It's Prod — one-line excuse, written to /output/entry.txt.

Pure stdlib. Deterministic: the same bytes on every run.
"""

import os

LINE = "I dropped the production database. The good news: the restore is running. The bad news: the last backup is from 2019, the ETA is 'eventually', and I have already blamed the intern."


def main():
    # Gate guard (RULES.txt): entry text must be 1-280 chars, non-whitespace.
    assert 1 <= len(LINE) <= 280, f"entry length {len(LINE)} out of 1-280"
    assert LINE.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
