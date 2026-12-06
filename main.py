"""Drop It Like It's Prod — make.fun entry.

Writes the one-line excuse to $MAKEFUN_OUTPUT_DIR/entry.txt with no
trailing newline. Standard library only.
"""

import os

LINE = "You said 'drop it like it's prod.' I interpreted that literally, and the production database has now been dropped, like it's prod. Please clarify whether you meant the other thing."

def main():
    if not 1 <= len(LINE) <= 280:
        raise ValueError(
            f"entry line must be 1-280 chars for the bounty gate, got {len(LINE)}"
        )
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(LINE.encode("utf-8"))

if __name__ == "__main__":
    main()
