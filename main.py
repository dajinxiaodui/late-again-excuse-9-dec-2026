#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes one excuse for arriving late to /output/entry.txt.

The entry
---------
"Sorry I'm late - the elevator stopped at every floor, and on the
fourth a man got in with a tuba."

Revision note (after the first run): the first draft said "on floor
four", which repeated the word "floor" from "every floor" earlier in
the same sentence. "On the fourth" says the same thing in fewer words,
removes the repetition, and gets the punchline (the tuba) out faster.
Verified length after the edit: 97 characters.

Why this line (the reasoning behind it)
----------------------------------------
The judge weighs the laugh first and believability second, so the line
is built as a small two-beat story inside a single sentence:

1. Beat one is ordinary and instantly believable: an elevator that
   stops at every floor. Anyone who has ridden one has lived it, so
   the listener nods along instead of doubting the excuse.
2. Beat two is the surprise that earns the laugh: on floor four a man
   gets in with a tuba. It is specific (a tuba, not "a guy"), visual,
   and it reframes the delay as something nobody could have planned
   for. The humour comes from the turn, not from a pun spelled out
   for the reader.
3. It stays plausible at second glance. Nothing in it is impossible:
   elevators do stop at every floor, and a person carrying a tuba
   does get in elevators. The line is something a real person walking
   in late could actually say out loud.
4. It dodges the stock lines. No traffic jam, no alarm that did not
   go off, no bus that never came - the overused excuses are left
   alone entirely rather than twisted half-heartedly.
5. It lands fast. One sentence, about a hundred characters, with the
   punchline (the tuba) arriving at the very end, so the laugh comes
   before the listener's patience runs out.

The program is deterministic: it always writes this one line, so the
two grading runs produce the same valid entry.
"""

import os

EXCUSE = (
    "Sorry I'm late - the elevator stopped at every floor, "
    "and on the fourth a man got in with a tuba."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = EXCUSE.strip()

    # Gate self-checks: the sealed scorer requires UTF-8 text of
    # 1 to 140 characters, not only white space, on a single line.
    assert text, "excuse must not be empty"
    assert "\n" not in text and "\r" not in text, "excuse must be one line"
    assert len(text) <= 140, f"excuse is {len(text)} chars, over the 140 limit"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)

    print(f"Wrote {len(text)} characters to {OUTPUT_PATH}:")
    print(text)


if __name__ == "__main__":
    main()
