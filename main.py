#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single original roast of the author's own Wi-Fi network to
/output/entry.txt. Pure standard library only.
"""

import os

ROAST = (
    "My Wi-Fi has five bars and the backbone of a wet noodle \u2014 it holds "
    "all day, then quits the exact second my boss says, \u201cYou\u2019re on mute.\u201d"
)


def main() -> None:
    text = ROAST.strip()
    assert 1 <= len(text) <= 180, f"roast is {len(text)} chars, must be 1-180"
    assert text.strip(), "roast must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
