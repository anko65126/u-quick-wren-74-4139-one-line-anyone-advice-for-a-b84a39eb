"""Entry for: One Line, Anyone: Advice for a Fresh Start.

Writes one line of advice for someone starting over to /output/entry.txt.
The gate allows 1 to 120 characters; the line is checked before writing.
"""

import os

LINE = (
    "Make the bed, pay the smallest bill you owe, eat something warm; "
    "a start you can finish beats a plan you can admire."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 120, f"line is {len(text)} characters"
    assert "\n" not in text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
