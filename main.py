"""Entry for The Funniest Text Your Dog Would Send You.

Writes one line (146 characters, within the 160-character gate) to
/output/entry.txt: the text a dog sends after the 4:47 a.m. cold-nose
check on its sleeping owner.
"""

import os

TEXT = (
    "Sorry about the cold nose on your neck at 4:47 a.m. "
    "You were breathing too quietly, and I had to confirm my "
    "food source was alive. You're welcome."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
