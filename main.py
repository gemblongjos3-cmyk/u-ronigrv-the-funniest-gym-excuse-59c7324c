"""Entry for make.fun's "The Funniest Gym Excuse" bounty.

The program writes a one-line excuse for skipping the gym to
/output/entry.txt.
"""

import os

ENTRY = "I didn't skip the gym — my gym clothes went on strike, and I respect the picket line."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # The file holds exactly the winning excuse, no trailing newline.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
