#!/usr/bin/env python3
"""The Moon Finally Answers Back — one line from the Moon."""
import os

LINE = "About time you asked. I've been watching you sleep for 4.5 billion years — you snore."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
