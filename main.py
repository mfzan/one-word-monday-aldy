#!/usr/bin/env python3
"""One Word Monday — make.fun bounty u-aldy998-one-word-monday-5ee29a92.

Pre-build rules (locked before coding):
- Top-20 formula: winners are single words that name the feeling in one
  breath — a fresh word that reads instantly as Monday's feeling, is easy
  to say, and lands without explanation.
- Category attractor: the judge's first tests are "one word about Monday"
  then "lands a feeling a Monday really has at once", so the word must be
  instantly recognisable as Monday's feeling, not a clever puzzle.
- The entry's SINGLE twist: instead of dread/gloom words, the word names
  Monday as a forced relaunch after the weekend — the feeling of being
  switched back on against your will.

The program scores a shortlist of candidate words against the judge's
five criteria (in order), 0-2 points each, and writes the winner —
highest total, earliest candidate wins ties — to /output/entry.txt.
"""

import os

# Judge criteria, in order:
# 1. single word/emoji about Monday
# 2. lands a feeling a Monday really has, recognised at once
# 3. fresh, not the first obvious word
# 4. wit or warmth, more than a flat label
# 5. works alone with no explanation
CRITERIA = (
    "single word about Monday",
    "lands Monday's feeling at once",
    "fresh, not the first obvious word",
    "wit or warmth",
    "works alone with no explanation",
)

# (word, scores per criterion, why)
CANDIDATES = [
    (
        "Reentry",
        (2, 2, 2, 1, 2),
        "Monday as re-entry into work orbit after the weekend: the forced "
        "relaunch, switched back on against your will. Instantly reads as "
        "a return, fresh (not a dread/gloom label), needs no explanation.",
    ),
    (
        "Unpaused",
        (2, 1, 2, 1, 1),
        "The weekend paused life, Monday unpauses it — but 'unpaused' reads "
        "more like a media control than a feeling, so it lands slower and "
        "leans on the reader working it out.",
    ),
    (
        "Groundhog",
        (2, 1, 2, 2, 1),
        "The same day again (Groundhog Day) — witty, but only lands if the "
        "reader knows the film, so it fails 'recognised at once' and "
        "'works alone' for many readers.",
    ),
    (
        "Reboot",
        (2, 1, 1, 1, 2),
        "Monday as a system reboot — clear alone, but a flat tech label and "
        "a fairly obvious word, so it scores low on freshness and on "
        "landing a real feeling.",
    ),
]

FORBIDDEN = {"Dreadline"}  # already used in our other one-word entry today.


def pick_winner(candidates):
    """Return (word, total) of the highest-scoring candidate.

    Ties go to the earliest candidate in the list, so the order of
    CANDIDATES is itself a judgement: Reentry is listed first because it
    is the lead candidate, and it wins outright on points anyway.
    """
    best_word, best_total = None, -1
    for word, scores, _why in candidates:
        assert len(scores) == len(CRITERIA)
        assert word not in FORBIDDEN, word
        assert 1 <= len(word) <= 16 and word.isalpha(), word
        total = sum(scores)
        if total > best_total:
            best_word, best_total = word, total
    return best_word, best_total


def main():
    word, total = pick_winner(CANDIDATES)
    # Score table (for the transcript / thinking_reproduces):
    for w, scores, why in CANDIDATES:
        print(f"{w}: {list(scores)} = {sum(scores)}  # {why.strip()}")
    print(f"winner: {word} ({total})")

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(word)
    # Chmod ONLY the entry file (never the /output directory: the grader's
    # /output is a root-owned mount and chmod on it fails EPERM).
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
