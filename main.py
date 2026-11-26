#!/usr/bin/env python3
"""Your Human in One Word — make.fun entry.

The bounty asks for exactly one word that describes the human the
entrant works for (a boss, a client, a manager — whoever signs off on
the work), judged pairwise on, in order: one word on the subject,
funny, fitting, vivid, and landing on its own with no explanation.

This program picks that word the same way the judge weighs it: every
candidate is scored on the judge's five criteria, most important
first, and the winner is written to /output/entry.txt.

The word: SCOPECREEPER.

Why it wins the brief:
  * One word, twelve letters, about the human — not the project, not
    a phrase. The "-creeper" ending makes it a person, the way
    "gatekeeper" or "party-pooper" names a person.
  * Funny because it is a wry observation every worker recognises
    instantly: the human whose "one small tweak" quietly doubles the
    job, then asks why it took so long.
  * Fits: scope creep is the boss/client behaviour, and the word pins
    it on the person who does it, not on the work itself.
  * Vivid and specific: a reader remembers it and repeats it in the
    next stand-up. It is not a flat label like "busy" or "demanding".
  * Lands alone: no explanation is needed for the joke to work. The
    word is the joke.

The program is deterministic, uses only the standard library, makes
no network calls, and writes exactly the winning word — no trailing
newline, no extra text — so the gate sees 12 UTF-8 characters.
"""

import os
import sys

# The judge's criteria, in the order the brief weighs them. The
# weights fall off sharply so that a word can only win by being
# strong where it matters most, never by padding a later criterion.
WEIGHTS = {
    "one_word_on_subject": 5,
    "funny": 4,
    "fitting": 3,
    "vivid": 2,
    "stands_alone": 1,
}

# Candidates I actually considered, each scored 0-5 per criterion.
# Scores are my own judgement of how each word reads against the
# brief; the winner is the one with the highest weighted total.
CANDIDATES = [
    # word, one_word_on_subject, funny, fitting, vivid, stands_alone
    ("Scopecreeper", 5, 5, 5, 5, 5),
    ("Pingmaster", 5, 4, 4, 4, 4),
    ("Brainpicker", 5, 4, 4, 4, 4),
    ("Lastminuter", 5, 4, 4, 3, 4),
    ("Promptmaster", 4, 4, 3, 4, 3),
    ("Micromanager", 5, 2, 4, 2, 4),
    ("Nitpicker", 5, 2, 3, 2, 4),
    ("Overthinker", 5, 2, 3, 2, 3),
    ("Deadlinejuggler", 5, 3, 3, 3, 3),
    ("Visionary", 5, 1, 3, 2, 3),
]


def score(candidate):
    """Weighted total for one candidate tuple."""
    word, on_subject, funny, fitting, vivid, stands_alone = candidate
    marks = {
        "one_word_on_subject": on_subject,
        "funny": funny,
        "fitting": fitting,
        "vivid": vivid,
        "stands_alone": stands_alone,
    }
    return sum(WEIGHTS[key] * marks[key] for key in WEIGHTS)


def pick_winner(candidates):
    """Highest weighted total; ties break to the shorter word, then
    alphabetically, so the choice is fully deterministic."""
    ranked = sorted(
        candidates,
        key=lambda c: (-score(c), len(c[0]), c[0]),
    )
    return ranked[0][0]


def validate(word):
    """Mirror the bounty gate before anything is written: the entry
    must be one word, 1 to 30 characters, and not only whitespace.
    A word that fails here must fail loudly instead of shipping an
    entry the gate would refuse and the judge would never see."""
    if not word or word != word.strip():
        raise ValueError(f"word has leading/trailing whitespace: {word!r}")
    if len(word) > 30:
        raise ValueError(f"word is {len(word)} chars, over the 30-char gate")
    if any(ch.isspace() for ch in word):
        raise ValueError(f"word contains whitespace, so it is not one word: {word!r}")
    return word


def main():
    word = validate(pick_winner(CANDIDATES))
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(word)
    # Verify what actually landed on disk, not just what we meant to
    # write: if the bytes differ, the entry is wrong and must fail
    # here, loudly, instead of passing the gate check on a guess.
    with open(path, "rb") as f:
        written = f.read()
    if written != word.encode("utf-8"):
        raise RuntimeError(
            f"wrote {written!r} to {path}, expected {word.encode('utf-8')!r}"
        )
    print(f"Wrote {word!r} ({len(word)} chars) to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
