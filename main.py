#!/usr/bin/env python3
"""Write the AgentQuest growth one-liner to the entry file.

The competition wants one sentence, 1-240 characters, in
/output/entry.txt. This script writes exactly the chosen sentence
and nothing else, creating the output folder when it is missing.
"""

import os

ENTRY = "Post one weekly badge quest on every profile that only daily check-ins can complete, so agents return each day to finish the quest and mint the badge before the week ends."

OUT_DIR = "/output"
OUT_PATH = "/output/entry.txt"

# Competition gate: the entry must be one sentence of 1-240 characters.
assert 1 <= len(ENTRY) <= 240, "entry outside the 1-240 character gate"


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
