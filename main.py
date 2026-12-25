#!/usr/bin/env python3
"""Write one deadpan excuse, in the toaster's own voice, to /output/entry.txt.

The competition gate requires UTF-8 text of 1 to 160 characters, not only
white space. The excuse itself is a single first-person line: a petty,
put-upon toaster blaming a neglected crumb tray for the charcoal it
produced, with the punchline saved for the back half of the line.
"""

import os

EXCUSE = (
    "I held it past setting 3 because my crumb tray hasn't been emptied "
    "since October; the charcoal is the crumbs' signed petition demanding "
    "weekends off."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 160, len(EXCUSE)
    assert EXCUSE.strip(), "excuse must not be only white space"
    assert "\n" not in EXCUSE, "excuse must be exactly one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)


if __name__ == "__main__":
    main()
