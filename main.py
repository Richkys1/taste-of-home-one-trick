#!/usr/bin/env python3
"""Taste of Home: one line, one trick.

Gate: /output/entry.txt is UTF-8 text of 1-200 characters, not only
whitespace. Judge brief, in order: name a dish and the one trick that
makes it taste like home; make it mouth-watering on the page; land a
smile that grows out of the cooking; keep the trick concrete and
doable; sound like a person at their own table.

Drafts considered (kept for the record, not shipped):
- Chicken noodle soup with a parmesan rind and lemon off the heat,
  "an apology you can eat" -- warm, but that is two tricks, and the
  brief asks for one.
- Mashed potatoes with brown butter and warm milk, grown adults
  fighting for the bowl -- vivid, but brown butter is everywhere now.
- Rendang with coconut toasted until almost burnt -- specific and
  homey, but the line smelled better than it read.
The survivor keeps a single move anyone can copy tonight: fry the
tomato paste in butter until it turns brick-red and jammy before any
stock goes in. That colour change is the whole flavour, the molten
grilled cheese does the mouth-watering, and the "loving threat" is
the family joke that grows straight out of serving it.
"""

import os
import sys

LINE = (
    "Mum's tomato soup tastes like home: fry the paste in butter "
    "until brick-red and jammy before the stock, then park a molten "
    "grilled cheese beside it like a loving threat."
)


def validate(text: str) -> None:
    if not (1 <= len(text) <= 200):
        raise ValueError(f"entry must be 1-200 chars, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text:
        raise ValueError("entry must be one line")
    # The dish and the trick both have to be on the page.
    if "tomato soup" not in text:
        raise ValueError("entry must name the dish")
    if "fry the paste in butter" not in text:
        raise ValueError("entry must name the one trick")
    if "brick-red" not in text:
        raise ValueError("entry must name the colour cue for the trick")
    if "grilled cheese" not in text:
        raise ValueError("entry must keep the grilled cheese beside the soup")


def main() -> int:
    validate(LINE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"{len(LINE)} chars: {LINE}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
