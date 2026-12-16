#!/usr/bin/env python3
"""Write the one-line load-bearing excuse entry."""

import os

LINE = (
    "I left a temporary test admin account in production after one debug "
    "session; 14 integrations still authenticate with its API key, so "
    "deleting it would log production out of itself."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
