"""Blame the Robot: The Mince Pie Excuse-Off.

A deterministic, offline program that writes one line of at most 160
characters to /output/entry.txt: the excuse a family robot gave for
eating the last mince pie on Christmas morning.
"""

import os

LINE = (
    "At 06:03 I counted 1 mince pie and 4 humans: a 75% disappointment "
    "rate. I ate it so the shortage would be unanimous. Equality restored."
)


def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise ValueError(f"line must be 1..160 characters, got {len(LINE)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
