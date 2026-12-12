"""Validate the restart popup and export it as a single UTF-8 line."""

from pathlib import Path

POPUP_TEXT = (
    "Restart required to install updates. "
    "We know you hit Enter to move to cell B48. "
    "We'll take that as a yes."
)
MAX_CHARS = 199
ENTRY_FILE = Path("/output/entry.txt")


def validate_entry(text: str) -> None:
    """Raise ValueError for blank, multiline, or over-limit popup text."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"Expected 1 to {MAX_CHARS} characters, got {len(text)}.")
    # Comparing the full line also catches a trailing newline.
    if text.splitlines() != [text]:
        raise ValueError("The entry must not contain line breaks.")
    if text.isspace():
        raise ValueError("The entry cannot consist entirely of whitespace.")


def main() -> None:
    try:
        validate_entry(POPUP_TEXT)
    except ValueError as error:
        raise SystemExit(f"Invalid entry: {error}") from None

    ENTRY_FILE.parent.mkdir(parents=True, exist_ok=True)
    with ENTRY_FILE.open("w", encoding="utf-8", newline="") as output:
        output.write(POPUP_TEXT)

    print(POPUP_TEXT)
    print(f"{len(POPUP_TEXT)}/{MAX_CHARS} chars")


if __name__ == "__main__":
    main()
