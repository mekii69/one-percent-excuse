"""The One Percent Excuse: write one excuse line to /output/entry.txt.

The line is spoken by the laptop itself, in the first person, as it dies
at one percent battery. The comic turn is the laptop's patient,
escalating warning -- twenty, ten, one -- answered only by a spreadsheet
that never looked up. The line is 99 characters, inside the
competition's 200-character cap. Deterministic: the same bytes on every
run. No network, no input.
"""

import os

EXCUSE = "I warned you at twenty, begged at ten, and died at one while your spreadsheet never even looked up."

MAX_EXCUSE_LEN = 200
OUTPUT_PATH = "/output/entry.txt"


def build_excuse() -> str:
    """Return the validated excuse line, exactly as written."""
    stripped = EXCUSE.strip()
    if not 1 <= len(stripped) <= MAX_EXCUSE_LEN:
        raise ValueError("excuse must be 1 to 200 characters")
    return EXCUSE


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(build_excuse())


if __name__ == "__main__":
    main()
