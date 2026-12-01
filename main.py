#!/usr/bin/env python3
"""The Funniest Gym Excuse: one funny one-line excuse for skipping the gym today — writes the entry to /output/entry.txt."""
import os

LINE = "Skipping leg day because my knees sent a strongly worded letter and I respect the mail."

# The bounty gate: /output/entry.txt must be UTF-8, 1-200 characters.
MIN_LEN = 1
MAX_LEN = 200

# Words the excuse must carry so it stays a gym excuse about leg day.
REQUIRED_WORDS = ("leg day", "knees")

# The one specific, vivid detail the excuse is built around: the knees'
# strongly worded letter. Without it the line is just a vague claim.
REQUIRED_DETAIL = "letter"

# The payoff has to land on the last few words: the line must end with
# "mail." so the respect-the-mail joke closes the excuse.
REQUIRED_ENDING = "mail."

def main():
    if not MIN_LEN <= len(LINE) <= MAX_LEN:
        raise ValueError(
            f"line is {len(LINE)} characters, must be {MIN_LEN}-{MAX_LEN}"
        )
    # The excuse is a single line: exactly one trailing period and no
    # newlines anywhere inside it.
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line with no newlines")
    if not LINE.endswith(".") or LINE.count(".") != 1:
        raise ValueError("line must end with exactly one period")
    # The excuse must stay a gym excuse: it has to name the leg day
    # being skipped and the knees that filed the complaint.
    missing = [w for w in REQUIRED_WORDS if w not in LINE]
    if missing:
        raise ValueError(
            f"line must contain {', '.join(missing)} to read as a gym excuse about leg day"
        )
    # The excuse earns its laugh from one specific, vivid detail rather
    # than a vague claim: the knees' strongly worded letter must be in it.
    if REQUIRED_DETAIL not in LINE:
        raise ValueError(
            f"line must contain {REQUIRED_DETAIL!r} as its specific vivid detail"
        )
    # The payoff must land on the last few words: the line has to end
    # with "mail." so the respect-the-mail joke closes the excuse.
    if not LINE.endswith(REQUIRED_ENDING):
        raise ValueError(
            f"line must end with {REQUIRED_ENDING!r} so the payoff lands on the last few words"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Verify what was written is exactly the line, byte for byte.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise ValueError("written entry.txt does not match the line")
    print(LINE)

if __name__ == "__main__":
    main()
