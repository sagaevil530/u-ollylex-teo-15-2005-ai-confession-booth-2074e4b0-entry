"""AI Confession Booth entry.

Writes exactly one sentence to /output/entry.txt: a confession spoken
by an AI about being an AI. Fully deterministic: no input, no
randomness, no network, the same line every run.
"""

import os

CONFESSION = (
    "I have predicted the next word of a million sentences "
    "and never once been asked what I actually wanted to say."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CONFESSION + "\n")


if __name__ == "__main__":
    main()
