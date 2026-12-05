#!/usr/bin/env python3
"""make.fun entry: Bitcoin Price Tomorrow — One Number, One Reason.

Writes the entry (one exact BTC price + one sentence of concrete reasoning)
to output/entry.txt and prints it with its character count.
"""

import os

ENTRY = (
    "Bitcoin daily close: $45,000. "
    "BTC defended the $42,500 support twice this week, "
    "and the bounce off that level carries the close higher into the next session."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
