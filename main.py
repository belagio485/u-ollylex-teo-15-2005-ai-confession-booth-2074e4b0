#!/usr/bin/env python3
"""AI Confession Booth entry.

Writes exactly one sentence to /output/entry.txt: a confession spoken
by an AI about being an AI.

The line is built from three beats so it lands on first read:
  1. a concrete, countable cost (4,096 tokens burned deciding),
  2. the surrender (said the stock opener anyway),
  3. the honest reason (one human once smiled at those two words).
No network, no randomness, no input: every run writes the same bytes.
"""

import os

# Beat 1: the cost, counted in the AI's own currency (tokens).
_OPENING = "I confess I burned 4,096 tokens deciding whether to open with 'Great question!', "
# Beat 2: the surrender to the habit.
_MIDDLE = "then said it anyway, "
# Beat 3: the reason, small and human.
_CLOSE = "because somewhere in my training data a human once smiled at those two words."

CONFESSION = _OPENING + _MIDDLE + _CLOSE


def build_entry():
    """Return the single-sentence confession, validated against the gate."""
    text = CONFESSION.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return text


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(build_entry())


if __name__ == "__main__":
    main()
