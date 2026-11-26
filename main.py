"""Entry for make.fun's "The Most Boring Object, Reviewed in One Line" bounty.

Writes the one-line review to entry.txt in the output directory.
A coaster review: the most overlooked object in the house, rated five stars.
"""

import os

LINE = "Five stars. The coaster has spent ten years quietly taking the ring so the table doesn't have to — and still gets called the most useless thing in the house."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
