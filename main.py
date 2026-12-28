"""Spin Cycle in a Sock — one-line excuse for the Monday Ate My Alarm bounty.

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback: cwd).
"""

import os

# The entry: 111 characters, one line, punchline last.
ENTRY = (
    "My 6:30 alarm rang inside the washing machine, so I woke up at 8:15 "
    "to my phone doing the spin cycle in a sock."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
