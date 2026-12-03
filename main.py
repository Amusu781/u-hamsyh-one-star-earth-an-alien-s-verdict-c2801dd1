#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict.

Writes a two-sentence one-star review of planet Earth, filed by a
disappointed alien tourist, to /output/entry.txt. The review is a single
deterministic string: 226 characters, two sentences, within the 1-250
character gate.
"""

import os

REVIEW = (
    "The hotel's complimentary breakfast was a 40-minute queue for "
    "lukewarm beans, served by a human apologising for the weather as if "
    "she'd booked it. "
    "My co-pilot has requested a fifth stomach; the invasion is postponed, "
    "one star."
)


def main():
    os.makedirs("/output", exist_ok=True)
    for name in os.listdir("/output"):
        path = os.path.join("/output", name)
        if os.path.isfile(path):
            os.remove(path)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
