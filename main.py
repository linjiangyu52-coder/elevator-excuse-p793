"""Entry for: The Funniest One-Line Excuse Your Elevator Gave for
Stopping Between Floors (make.fun).

The program writes exactly one line of English, in the elevator's own
first-person voice, to /output/entry.txt. When /output is not present
(local runs), it falls back to ./entry.txt so the line can be checked
by hand before submission.
"""

import os
import sys

# The excuse: one concrete, petty grudge. The parrot in 6B has learned
# the arrival chime and screams it back through the shaft all day, so
# the car parked itself in the one stretch of building with no doors,
# no audience and, best of all, no answering ding.
LINE = (
    "I stopped between 5 and 6 because 6B's parrot learned my ding "
    "and screams it back all day; I wanted one floor where nobody "
    "answers."
)

MAX_CHARS = 160


def validate(line: str) -> None:
    """Fail loudly if the line would break the competition format."""
    if not line.strip():
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    if line.startswith('"') and line.endswith('"'):
        raise ValueError("entry must not be wrapped in quotation marks")


def output_path() -> str:
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main() -> int:
    validate(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {len(LINE)} characters to {path}")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
