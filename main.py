#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""One Sentence: The Lie You Tell Yourself Every Morning.

Writes one deterministic sentence to /output/entry.txt and prints it.
Python standard library only, no network access.
"""

SENTENCE = (
    "Tonight I'll be in bed by ten, I promise at 6:40 after two snoozes, "
    "coffee going cold in my hand, knowing I'll be scrolling recipes "
    "I'll never cook at 1:47 while my 6:30 alarm waits."
)


import os


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE + "\n")
    print(SENTENCE)


if __name__ == "__main__":
    main()
