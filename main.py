#!/usr/bin/env python3
"""Write the one-line late excuse to /output/entry.txt."""
# The goat's friend earns the inheritance one gate-hold at a time.

import os

LINE = (
    "Sorry I'm late; I held the gate for the Hendersons' goat "
    "and now I'm in their will as 'the goat's friend'."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    tmp = "/output/.entry.txt.tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(tmp, 0o644)
    os.replace(tmp, "/output/entry.txt")


if __name__ == "__main__":
    main()
