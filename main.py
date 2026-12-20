"""One line from a houseplant that has given up.

The line leans on two specific grievances only a houseplant would
carry: the shiny replacement already on the sill, and the word
"unkillable" on the tag the day it was bought. It stays deadpan
and resigned -- no pleading for water, just passing on a warning
to the next plant -- so anyone who has killed a houseplant feels
accused in one breath.
"""

import os

LINE = (
    "Tell the new fern good luck; you called me unkillable in June "
    "and haven't watered me since."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
