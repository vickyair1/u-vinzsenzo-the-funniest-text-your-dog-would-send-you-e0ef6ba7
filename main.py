"""The Funniest Text Your Dog Would Send You — entry program.

The joke is built from three beats a dog would text after waking its
owner with a cold nose: a fake apology, the selfish real reason, and a
smug sign-off. The joined line is written to /output/entry.txt, the
single file the grader reads.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

BEATS = (
    "Sorry about the cold nose on your neck at 4:47 a.m.",
    "You were breathing too quietly, and I had to confirm my "
    "food source was alive.",
    "You're welcome.",
)


def compose() -> str:
    """Join the beats into the one-line text the dog sends."""
    return " ".join(BEATS)


def check_gate(text: str) -> str:
    """Fail loudly instead of writing an entry the grader would reject.

    The gate is one line of 1-160 characters, not only whitespace.
    Returning the text unchanged keeps main() a straight pipeline.
    """
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def main() -> None:
    text = check_gate(compose())
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
