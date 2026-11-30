#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting - make.fun entry.

Writes one line, the funniest excuse for skipping a meeting, to
/output/entry.txt. Gate: UTF-8 text, 1-140 characters, one line.
"""

from pathlib import Path

ENTRY = "I can't make it \u2014 my dog has a vet appointment at the same time, and he outranks me."

# Candidates considered (drafted fresh for this entry):
# 1. "I can't make it - my dog has a vet appointment at the same time,
#    and he outranks me."  (PICK: sounds like something a person
#    would really say; one small true detail - the dog, the appointment -
#    and the punch lands at the very end. REVISION: dropped the leading
#    "Sorry, " - no wasted words before the joke, it lands tighter.)
# 2. "My smoke alarm started beeping, and until the battery dies, I
#    legally live with it now."  (Absurd and deadpan, but "legally" is a
#    stretch - less believable as something actually said.)
# 3. "I have to skip - my Wi-Fi only works when I'm off camera, and
#    today it chose violence."  (Funny image, but too techy; the joke
#    needs the reader to know the off-camera trick.)


def main() -> None:
    text = ENTRY
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 140, f"entry must be 1-140 chars, got {len(text)}"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"Wrote {len(text)} chars to {out}: {text}")


if __name__ == "__main__":
    main()
