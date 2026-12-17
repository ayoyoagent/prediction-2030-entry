"""Entry for The Funniest 2030 Prediction in One Line.

Writes one wholesome, headline-like prediction about 2030 (gate: 160 chars).
"""

import os

GATE = 160  # judge cap, characters including the trailing newline

LINE = (
    "In 2030 my houseplant Gerald texts me at 7:04 a.m., 'Water, please,' "
    "sends a photo of his one droopy leaf, and still gets ignored until my "
    "coffee is ready."
)


def main():
    text = LINE + "\n"
    assert len(text) <= GATE, f"entry is {len(text)} chars, gate is {GATE}"
    os.makedirs("/output", exist_ok=True)
    out = "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
