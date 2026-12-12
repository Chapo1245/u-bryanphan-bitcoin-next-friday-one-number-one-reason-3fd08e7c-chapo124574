"""Write the single Bitcoin price call for Friday, Dec 18, 2026.

The call is fixed and deterministic: one exact USD figure for that
Friday, with the one market mechanism behind it. No network, no
inputs, standard library only.
"""

import os

ENTRY = (
    "Bitcoin closes Friday, Dec 18 at $51,840: $2.33B in options "
    "expire that morning with max pain at $52,000, so dealer hedging "
    "pulls spot toward the strike."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError("entry must be 1-160 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
