"""Write the entry text: a one-line excuse for forgetting a birthday.

The excuse reframes the miss as generosity: the sender was giving the
birthday person a head start on being the younger-looking one. At 99
characters the line stays well under the 200-character gate and helps
the byte tie-break.
"""

import os

LINE = "I didn't forget your birthday; I was just giving you a head start on being the younger-looking one."


def main() -> None:
    # Gate: UTF-8, one line, 1-200 characters, not only whitespace.
    assert LINE.strip() and 1 <= len(LINE) <= 200 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
