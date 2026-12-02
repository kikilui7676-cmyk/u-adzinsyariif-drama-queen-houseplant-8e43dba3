"""Drama Queen Houseplant — make.fun one-liner entry.

Writes the plant's own one-line complaint to $MAKEFUN_OUTPUT_DIR/entry.txt.
Final line (125 chars, tournament winner after 3 revision rounds):
"Day twelve without water: my leaves are crispy, my soil has shrunk from the pot, and even the cactus next door is judging me."
"""

import os

LINE = "Day twelve without water: my leaves are crispy, my soil has shrunk from the pot, and even the cactus next door is judging me."


def main() -> None:
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
