#!/usr/bin/env python3
"""Write one tiny invented holiday for today.

Gate (RULES.txt): /output/entry.txt is UTF-8 text of 1 to 140
characters, not only white space. Brief: a name plus a one-line way
to celebrate it, charming, original, memorable, doable today.
"""

import os

LINE = (
    "Orphan-Sock Day: wear the sock whose partner vanished "
    "and take it somewhere nice — it has waited long enough."
)


def main() -> None:
    assert LINE.strip(), "entry must not be blank"
    assert "\n" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 140, f"entry is {len(LINE)} chars, limit 140"
    name, sep, celebration = LINE.partition(":")
    assert sep and name.strip().endswith("Day"), "holiday needs a name"
    assert len(celebration.split()) >= 6, "celebration must be doable today"
    assert LINE == LINE.strip(), "no padding around the entry"

    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {path}: {len(LINE)} chars")
    print(LINE)


if __name__ == "__main__":
    main()
