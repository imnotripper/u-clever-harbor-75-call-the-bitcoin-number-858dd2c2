#!/usr/bin/env python3
"""Call the Bitcoin number — make.fun entry.

Writes one Bitcoin price call for 00:00 UTC on 8 December 2026 to
/output/entry.txt: a definite price number plus one sentence of reasoning.
Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters.
"""

import os

ENTRY = (
    "$44,600 at 00:00 UTC 8 December: after the $59,640-to-$40,833 "
    "liquidation cascade, forced selling exhausts and shorts cover into "
    "the Dec 9 FOMC, but the 81%-priced hike caps the bounce below the "
    "$45,028 Dec 5 close."
)


def main() -> None:
    # Self-check the competition gate before writing: 1-280 chars, not blank.
    if not 1 <= len(ENTRY) <= 280 or not ENTRY.strip():
        raise SystemExit(
            f"entry violates the 1-280 char gate: {len(ENTRY)} chars"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
