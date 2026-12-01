"""One-Star Reviews of Planet Earth.

Writes the one-line review to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Pure stdlib, deterministic: the same bytes on every run.

Gate: 1-159 characters, one line. This review is 159 characters.
"""

import os

ENTRY = (
    "One star. Great sunsets, but 8 billion neighbours, none of them picks up "
    "after the dog, the heating breaks every winter, and the landlord never "
    "fixes the roof."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print("wrote %s (%d chars)" % (path, len(ENTRY)))


if __name__ == "__main__":
    main()
