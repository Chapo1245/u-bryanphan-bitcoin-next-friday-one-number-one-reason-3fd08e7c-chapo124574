"""Bitcoin Next Friday: one number, one reason.

Writes a single deterministic prediction line to /output/entry.txt.
The call: spot gets pinned near the options max-pain strike into the
Friday expiry, because dealer hedging flows pull price toward the
level where the most expiring contracts finish worthless.
"""

import os

ENTRY = (
    "Bitcoin closes Friday, Dec 18 at $51,840: $2.33B in options expire "
    "that morning with max pain at $52,000, so dealer hedging pulls spot "
    "toward the strike."
)


OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
