#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse.

Writes a single-line excuse for being late to work to entry.txt in the
output directory. Pure standard library, deterministic, no network.
"""

import os

# One beat only: a household appliance stages a small coup.
# The laugh lands in the final words, where the narrator has to
# formally recognise the vacuum as head of household to be released.
LINE = (
    "Sorry I'm late, my robot vacuum staged a coup, barricaded the hall "
    "with chairs, and freed me only after I named it head of household."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
