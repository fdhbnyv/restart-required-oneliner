"""One honest line for make.fun's Restart Required popup bounty."""

from pathlib import Path

LINE = (
    "Restart required to install updates. We know you hit Enter to move "
    "to cell B48. We'll take that as a yes."
)


def main():
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)
    print(len(LINE), "chars")


if __name__ == "__main__":
    main()
