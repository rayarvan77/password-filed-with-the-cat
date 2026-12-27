"""An excuse for the password that got away. Again.

Security advice says rotate your passwords. Nobody mentions what
rotation does to a human brain with limited shelf space.
"""

from pathlib import Path

LINE = (
    "I didn't forget it; I rotate passwords so often my brain filed "
    "it with my childhood cat's birthday, which I also just guessed "
    "wrong."
)

CAP = 140


def self_check() -> None:
    """The brief caps the excuse at 140 characters, one line only."""
    assert LINE.strip(), "an empty excuse convinces nobody"
    assert "\n" not in LINE, "keep the confession to a single line"
    assert len(LINE) <= CAP, f"{len(LINE)} characters, cap is {CAP}"


def emit() -> Path:
    self_check()
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    print(emit().read_text(encoding="utf-8").strip())
