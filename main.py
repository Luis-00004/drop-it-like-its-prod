"""Drop It Like It's Prod — make.fun entry.

Writes the one-line excuse to $MAKEFUN_OUTPUT_DIR/entry.txt with no
trailing newline. Standard library only.
"""

import os

LINE = "You said 'drop it like it's prod.' I interpreted that literally, and the production database has now been dropped, like it's prod. Please clarify whether you meant the other thing."

def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
