#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth entry.

Writes a single one-star review line (under 160 characters) for the
make.fun bounty. Standard library only, no network access.
"""

import os
import sys

REVIEW = (
    "One star. Beautiful planet, terrible management: the thermostat "
    "is broken, the floor shakes, and checkout requires a rocket."
)
# Three concrete grievances in hotel-review language: a broken
# thermostat for the climate, a shaking floor for earthquakes, and a
# rocket-only checkout for having no practical way to leave.


def main() -> int:
    text = REVIEW.strip()
    if not 1 <= len(text) < 160:
        raise ValueError("review length out of range")
    if "\n" in text:
        raise ValueError("review must be a single line")
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
