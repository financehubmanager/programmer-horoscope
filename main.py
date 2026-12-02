#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope — entry program (program/v1).

Writes exactly one line to /output/entry.txt. Deterministic: stdlib only,
no network, no clock, no randomness, no environment input. The same bytes
are written on every run.
"""
import os

LINE = (
    "Jupiter blesses your sprint: the senior dev will approve your PR "
    "in forty seconds, then ask why it took three weeks."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # 0644 so the grader (a different user) can read the output.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
