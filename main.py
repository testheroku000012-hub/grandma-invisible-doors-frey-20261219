"""Explain Your Job to Grandma in One Line.

A cybersecurity job explained through a house grandma already knows:
lock the invisible doors, then check for the forgotten window.
One sentence, 21 words, plain words. Stdlib only.
"""

import os

LINE = (
    "Grandma, I lock my company's invisible doors, then spend all "
    "day checking whether clever strangers found a window I forgot "
    "existed."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert len(LINE.split()) <= 25, len(LINE.split())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
