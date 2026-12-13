"""Taste of Home: One Line, One Trick — entry 1.

The whole entry is one home recipe line: a named dish plus the single
measured trick that makes it taste like home. Running this program
writes that line to /output/entry.txt (UTF-8, no trailing newline)
and prints it to stdout.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# One dish, one trick: mayonnaise instead of butter on the outside,
# so the crust shatters over a molten middle.
LINE = (
    "Grandpa's grilled cheese gets 1 tablespoon of mayonnaise spread "
    "outside instead of butter, so it shatters crisp over a molten "
    "middle while Dad pretends not to take notes."
)


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
