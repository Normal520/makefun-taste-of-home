#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick — write one home recipe line."""

import os

LINE = (
    "Grandma's juicy pork dumplings: whisk 3 tbsp ginger water into the "
    "pork till it drinks every drop, chill 20 minutes, then pinch each "
    "one shut like you're tucking it in for winter."
)


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        # Local fallback when /output is not writable.
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    print(LINE)
    print(f"({len(LINE)} characters -> {path})")


if __name__ == "__main__":
    main()
