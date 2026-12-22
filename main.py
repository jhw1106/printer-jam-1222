#!/usr/bin/env python3
"""Page 2, Not Page 1.

Writes one line: the printer's own excuse for jamming again
(at most 160 characters) to /output/entry.txt.
"""

import os

LINE = (
    "I could smell your deadline, so I ate page 2 of the contract - "
    "not page 1, I'm not a monster, just the page with your signature."
)


def main():
    # A petty machine, but a principled one.
    # The orange light blinks with intent.
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
