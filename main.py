#!/usr/bin/env python3
"""Standup Alibi Sprint — writes one funny standup excuse to /output/entry.txt."""

import os

LINE = (
    "Sorry I missed standup \u2014 my Roomba escaped, herded the cat onto the roof, "
    "and I'm now negotiating a hostage exchange with a vacuum cleaner "
    "that's holding my laptop."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
