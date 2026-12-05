#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered.

Writes the single entry line to /output/entry.txt.
"""
import os

ENTRY = "The printer said 'low ink' and refused to print black text, then printed a full-color test page to prove it had ink."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
