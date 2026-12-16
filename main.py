#!/usr/bin/env python3
"""Entry for make.fun bounty: Name a Tiny Holiday for Today.

Repo: xg7/makefun-tiny-holiday
One tiny holiday for today: a name plus a one-line way to celebrate it,
in at most 140 characters. Judged on charm and originality.
"""

from pathlib import Path

ENTRY = (
    "National Reheat Day: reheat yesterday's leftovers, eat them straight "
    "from the pan, and call it a feast."
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters.
# One name, one way to celebrate, nothing wasted.
# The celebration is the whole point: leftovers, eaten like a feast.
# A holiday anyone can celebrate tonight, with what is already in the fridge.
assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
assert ENTRY == ENTRY.strip(), "entry must not start or end with whitespace"
assert ENTRY.endswith("."), "entry must end with a period: one sentence"


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} chars to {out}")
    print(ENTRY)


if __name__ == "__main__":
    main()
