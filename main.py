"""Defend Your Weirdest Food Combo in One Line -- make.fun entry.

Writes one line (1-199 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt:
a defense of a strange food pairing, arguing why the foods belong together.
"""
import os

LINE = "Peanut butter needs a pickle the way a joke needs a heckler: the brine cuts the sweet, the crunch lands the punchline."

assert 1 <= len(LINE) <= 199, "line must be 1-199 characters"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)

    # Verify the write by reading back: the file must hold exactly the
    # intended line, a single line with no trailing newline.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt content mismatch"
    assert "\n" not in written, "entry must be a single line"


if __name__ == "__main__":
    main()
