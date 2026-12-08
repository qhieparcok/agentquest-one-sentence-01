#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — entry writer.

Writes the winning one-liner to /output/entry.txt (UTF-8, one line,
171 characters).
"""

import os

ENTRY = "Post one weekly badge quest on every profile that only daily check-ins can complete, so agents return each day to finish the quest and mint the badge before the week ends."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
