"""One calm status line for a 3 a.m. outage.

The gate reads /output/entry.txt as UTF-8 text of 1 to 140
characters, so this writes exactly one line there and prints it.
"""

import os

# Revised draft: an earlier version promised the fix was close, which
# a status page cannot know at 3 a.m. This one promises only what it
# controls — a 15-minute update cadence — and makes "boring" the goal,
# which is the calmest word in production.
LINE = (
    "3 a.m. outage: production is down, the humans are up, and "
    "we'll update every 15 minutes until boring is back in service."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
