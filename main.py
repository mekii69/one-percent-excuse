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


def main() -> None:
    stripped = EXCUSE.strip()
    if not 1 <= len(stripped) <= MAX_EXCUSE_LEN:
        raise ValueError("excuse must be 1 to 200 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
