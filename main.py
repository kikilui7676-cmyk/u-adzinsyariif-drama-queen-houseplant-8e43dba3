#!/usr/bin/env python3
"""Drama Queen Houseplant — v2 entry writer.

Writes the plant's last words to $MAKEFUN_OUTPUT_DIR/entry.txt.

The line is assembled from three dramatic beats so the voice stays one
character throughout: a dying declaration, two farewells, and one final
accusation aimed at the owner. The gate allows 1-140 characters; the
assembled line is 134.
"""

import os
import sys

# Beat 1 — the dying declaration, with absurd precision.
OPENING = "My last words, day 14:"

# Beat 2 — farewells, in ascending emotional order: love, then forgiveness.
FAREWELLS = [
    "tell the spider I loved him",
    "tell the cactus I forgive him",
]

# Beat 3 — the turn: the accusation, shouted at the owner.
ACCUSATION = "tell my owner the watering can was RIGHT THERE."


def compose() -> str:
    """Join the three beats into the single entry line."""
    farewell_clause = ", ".join(FAREWELLS)
    return f"{OPENING} {farewell_clause}, and {ACCUSATION}"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    line = compose()
    if not line.startswith(OPENING):
        print("composed line lost its opening beat", file=sys.stderr)
        return 1
    if not 1 <= len(line) <= 140:
        print(f"entry is {len(line)} chars, outside the 1-140 gate", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the gate counts characters, and the entry is
    # exactly the 134-character line, nothing more.
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
