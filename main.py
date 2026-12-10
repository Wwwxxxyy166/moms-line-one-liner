#!/usr/bin/env python3
"""Write the make.fun entry line for Your Mom's Most Repeated Line.

Deterministic, stdlib only. Writes the entry exactly (no trailing
newline) to /output/entry.txt.
"""

import os

ENTRY = "Did you eat? You sound thin - eat something warm, put your jacket on, and call me the minute you get home."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
