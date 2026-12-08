"""Entry for One Line, Anyone: Advice for a Fresh Start.

Writes one line of advice (at most 120 characters) to /output/entry.txt.
The line favours a small, finishable act over a grand plan: when a life
has come apart, proof that one ordinary thing can still be completed
does more than any promise about next month.
"""

import os

ADVICE = (
    "Start embarrassingly small: wash one cup, make the bed, "
    "walk to the corner. Life restarts one finished thing at a time."
)


def main() -> None:
    # The gate accepts 1..120 characters; fail loudly here rather than
    # shipping an invalid entry if the line is ever edited past the cap.
    if not 1 <= len(ADVICE) <= 120:
        raise ValueError(f"advice line is {len(ADVICE)} characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ADVICE)


if __name__ == "__main__":
    main()
