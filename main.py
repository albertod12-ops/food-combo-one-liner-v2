#!/usr/bin/env python3
"""Write one line defending a weird food combo to /output/entry.txt.

The line is fixed text: avocado with sweet coffee, the way it is drunk in
Jakarta — dessert, not a dare. The fruit's fat tames the coffee's bitterness
the way cream does, and the last phrase answers the avocado-toast
expectation with the punch landing on the final word. The program writes
it byte for byte, deterministically, with mode 0644 so the grader can read
it. No randomness, no network, no environment input.
"""

import os

ENTRY = "In Jakarta, avocado with sweet coffee is dessert, not a dare \u2014 the fat tames the bitterness the way cream tames coffee, and it never needed the toast."


def main() -> None:
    assert 0 < len(ENTRY) < 200, "entry must be 1-199 characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
