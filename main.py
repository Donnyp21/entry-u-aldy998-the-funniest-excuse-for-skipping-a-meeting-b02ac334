"""The Funniest Excuse for Skipping a Meeting.

Writes one line to /output/entry.txt: the funniest excuse for skipping a
meeting. The joke is recursion with a straight face — the calendar itself
books a meeting about the missed meetings, and that meeting is suddenly the
one that cannot be missed. "My meeting attendance" is tighter and more
bureaucratically deadpan than "why I keep missing meetings", and dropping
"just" gets to the joke a beat faster. It sounds like something a real
person would actually type, and the punch lands in the last six words.
"""

import os

LINE = "Sorry, I can't make the meeting — my calendar booked a meeting to discuss my meeting attendance, and I can't miss that one."

# The gate allows 1 to 140 characters; fail loudly instead of submitting invalid.
MAX_CHARS = 140
assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} characters, cap is {MAX_CHARS}"
assert "\n" not in LINE, "entry must be a single line"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
