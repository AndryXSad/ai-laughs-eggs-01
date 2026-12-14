import os
from pathlib import Path

# Design: a confidence rewrite escalates an ordinary shopping list into a
# military operation. The contrast is the joke: mundane eggs, absolute resolve.
LINE = (
    "I asked my AI to sound confident; now my shopping list reads: "
    "'Secure eggs. No retreat. Failure is not an option.'"
)


def main() -> None:
    assert 1 <= len(LINE) <= 140
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
