"""Defend a weird food combo in one line.

Writes a single-line defense of crushed salt-and-vinegar chips folded
into vanilla ice cream to $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic: the output is a fixed string constant.
"""

import os

ENTRY_LINE = (
    "Crushed salt-and-vinegar chips folded into vanilla ice cream turn "
    "dessert into a dare that pays off: cold cream, sharp vinegar bite, "
    "and a crunch in every spoonful."
)


def main() -> None:
    line = ENTRY_LINE.strip()
    if not line:
        raise SystemExit("error: entry line is empty")
    if len(line) >= 200:
        raise SystemExit(
            f"error: entry line is {len(line)} characters, must be under 200"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
