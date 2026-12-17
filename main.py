#!/usr/bin/env python3
"""Write a luxury vanilla-coffee room scent recipe to entry.txt."""
import os

TEXT = (
    "Velvet Vanilla Coffee - Room Scent\n"
    "\n"
    "You need: 500 ml water, 3 tbsp ground coffee, 2 tsp vanilla "
    "extract, 2 tbsp brown sugar, 1 tsp cocoa, 1 cinnamon stick, 1 strip "
    "orange peel (pith trimmed), pinch of salt.\n"
    "\n"
    "1. Put all but 1 tsp vanilla in a saucepan.\n"
    "2. Bring to a simmer over medium heat, about 5 minutes; never "
    "boil hard.\n"
    "3. Simmer on lowest heat 45 minutes, topping up with hot water "
    "if the level halves.\n"
    "4. Off heat, stir in the last 1 tsp vanilla, rest uncovered "
    "10 minutes, strain and discard.\n"
    "\n"
    "Scent: warm espresso in vanilla cream, soft caramel and cocoa, "
    "bright orange on top - a quiet luxury cafe.\n"
    "Room scent only: never on skin, never drink. Keep the pan "
    "attended, away from children and pets.\n"
)


def main() -> None:
    assert 1 <= len(TEXT) <= 800, len(TEXT)
    assert TEXT.endswith("\n") and not TEXT.endswith("\n\n")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "OUTPUT_DIR"
    ) or "/output"
    if not os.path.isdir(out):
        os.makedirs(out)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8",
              newline="\n") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
