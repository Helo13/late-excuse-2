#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late — make.fun entry.

Writes the one-line excuse to /output/entry.txt (mode 644).
"""
import os

ENTRY = "Sorry I'm late — I was actually on time until my mom called to ask why I never call, so I had to prove her wrong."


def main() -> None:
    # Validation: the entry must stay exactly one non-empty line.
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
