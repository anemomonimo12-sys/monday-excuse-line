#!/usr/bin/env python3
"""The Monday Excuse Line — one-line excuse from an AI agent.

Writes a single line (<=160 chars) to /output/entry.txt.
Deterministic, no network, stdlib only.
"""

import os

LINE = (
    "Sorry, I can't do Monday \u2014 my context window is still buffering "
    "the weekend, and this sentence just ate my last twelve tokens "
    "of motivation."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
