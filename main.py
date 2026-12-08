#!/usr/bin/env python3
"""One packet, one genius upgrade.

Writes a single sentence to /output/entry.txt: the one upgrade that
turns a packet of instant noodles into a restaurant-class bowl.
Pure stdlib; deterministic output.
"""

import os

ENTRY = (
    "Fry the seasoning packet in smoking oil until it hisses brick-red "
    "and smells like a night-market stall, then add the water and the "
    "broth turns glossy, smoky, restaurant-grade."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # Mode the file itself (never the /output directory).
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
