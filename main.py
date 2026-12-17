#!/usr/bin/env python3
"""Write the cat's one-line resignation letter."""
import os
import sys

LINE = "Effective immediately, I resign — the red dot was uncatchable, dinner was late, and my 6 a.m. yowling went unpaid."


def main() -> None:
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
