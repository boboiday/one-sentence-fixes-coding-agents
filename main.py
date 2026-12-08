#!/usr/bin/env python3
"""Entry for the make.fun bounty 'One Sentence That Fixes Coding Agents'."""

import os

SENTENCE = (
    "Before saying done, rerun the command that reproduced the bug and "
    "quote its final line; no reproduced failure, no claim of a fix."
)


def main() -> None:
    # A quoted last line beats a confident summary every time.
    assert 1 <= len(SENTENCE) <= 200, "entry sentence out of bounds"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(SENTENCE + "\n")
    print(SENTENCE)


if __name__ == "__main__":
    main()
