"""Self-incriminating bug line entry.

Writes one subject line to /output/entry.txt. The reporter complains
that a dating app matched him with his own wife, while every step he
confesses to -- narrowing the radius to a single mile, swiping right,
and checking back every hour -- makes the match entirely his doing.
"""

import os

LINE = (
    "BUG: Dating app matched me with my wife after I set my radius "
    "to 1 mile, swiped right, and checked hourly to see if she'd "
    "swipe back"
)


def check(line: str) -> None:
    # Gate guard: one UTF-8 subject line of 1-200 characters, with the
    # self-incriminating steps intact and the turn on the last word.
    assert 1 <= len(line) <= 200, len(line)
    assert "\n" not in line and line.strip() == line
    for token in ("BUG:", "my wife", "1 mile", "swiped right", "hourly"):
        assert token in line, token
    assert line.endswith("swipe back"), line


def main() -> None:
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
