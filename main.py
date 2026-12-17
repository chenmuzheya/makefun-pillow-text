"""Write the pillow's one-line entry to /output/entry.txt.

The pillow speaks in a tired, deadpan voice: it has been flipped to
the cool side four times at midnight, and gently calls out that the
sleeplessness is not really about the pillow at all.
"""

import os

TEXT = "Midnight. You've flipped me to the cool side four times — we both know the problem isn't the pillow."

assert len(TEXT) <= 140, f"Entry is {len(TEXT)} characters, over the 140 limit"
assert TEXT.endswith("."), "Entry must end with a period"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
