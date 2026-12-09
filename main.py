"""Entry for make.fun: How to Make Madam Moiselle Perfume."""
import os

# The entry text: 278 characters, limit 280.
# Written by this program to $MAKEFUN_OUTPUT_DIR/entry.txt, no trailing newline.
LINE = (
    "Blend 10 drops bergamot, 8 orange, 6 mandarin and 4 orange blossom "
    "over 6 rose, 5 jasmine, 3 ylang ylang and 2 mimosa, on patchouli, "
    "white musk, vanilla, vetiver, tonka and opoponax in 30 ml alcohol. "
    "Macerate 4 weeks, shake daily, then filter, patch-test first, never near eyes."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
