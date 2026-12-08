"""Write a single sentence of advice for someone starting over."""

from pathlib import Path

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"

WAKE_TIME = "6:30"
MIN_CHARS = 1
MAX_CHARS = 120


def compose_advice() -> str:
    opening = f"Tonight, set an alarm for {WAKE_TIME}"
    preparation = "put your shoes beside it"
    action = "walk to the corner and back"
    closing = "before deciding anything else"
    sentence = f"{opening}, {preparation}, and {action} {closing}."
    return sentence


def main() -> None:
    advice = compose_advice()
    assert MIN_CHARS <= len(advice) <= MAX_CHARS, len(advice)
    # The entry must stay a single sentence: one closing period, no exclamation.
    assert advice.endswith(".") and advice.count(".") == 1
    assert "!" not in advice
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(advice + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
