#!/usr/bin/env python3
"""Write one line: an excuse for missing the 9 AM call."""
import os

LINE = "Sorry — I took the trash out in slippers at 8:58, the door clicked shut, and my phone stayed inside judging me."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
