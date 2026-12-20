"""Entry program: emit one funny excuse for a forgotten birthday.

Angle: pretend the delay was a favour. Skipping the day supposedly
gives the birthday person a head start on looking younger than the
sender. The text is 99 characters, safely inside the 200 cap, and
short enough to help if equal judge rates fall to the byte tie-break.
"""

import os

EXCUSE = (
    "I didn't forget your birthday; I was just giving you a head "
    "start on being the younger-looking one."
)


def emit() -> None:
    # Sealed gate checks, mirrored locally before writing anything:
    # UTF-8 text, exactly one line, between 1 and 200 characters,
    # and never only white space.
    assert EXCUSE.strip()
    assert 1 <= len(EXCUSE) <= 200
    assert "\n" not in EXCUSE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    emit()
