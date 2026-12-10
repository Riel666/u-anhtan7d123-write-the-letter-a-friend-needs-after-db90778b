#!/usr/bin/env python3
"""Write one entry for "Write the Letter a Friend Needs After Their First Crypto Mistake" to /output/entry.txt.

The entry is "While Your Hands Are Shaking": plain UTF-8 text under the 700-character
competition cap, no trailing newline. Python 3, standard library only,
no network.
"""

import os

ENTRY = "Hey. I know that sick, hot feeling — refreshing the chart hoping the number will apologise. It won't, and that is not the same as you being foolish; almost everyone pays tuition once.\nHere is the one lesson I kept from mine: never make a money decision while your hands are shaking. Close the app, sleep, and decide in the morning with a clear head. The loss stays the same size, but you stop adding panic to it.\nYou learned the expensive way, but you learned. I'm still here, and so are you. — A friend who has been there"


def main():
    assert 1 <= len(ENTRY) <= 700, len(ENTRY)
    assert ENTRY == ENTRY.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
