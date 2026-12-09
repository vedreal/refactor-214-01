#!/usr/bin/env python3
"""Write the winning one-line commit message to /output/entry.txt.

The line is a deadpan commit subject: a "minor cleanup" whose diff
stats (+4,812 / -4,790 across 214 files) betray the understatement,
closed with "barely touched anything" as the cheerful denial.
Deterministic, stdlib only, no network, no randomness.
"""

LINE = "refactor: minor cleanup (+4,812 / -4,790 across 214 files, barely touched anything)"


def main():
    assert 1 <= len(LINE) <= 140, f"line must be 1-140 chars, got {len(LINE)}"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "line must be a single line"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
