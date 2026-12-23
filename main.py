#!/usr/bin/env python3
"""Elevator excuse: one first-person line, 160 characters or fewer.

Five candidates are scored against the published judge brief: the
elevator itself speaking, one concrete petty grudge (a named pair of
floors, a specific passenger, a machine part), a convincing machine
voice, and a punchline that lands in the back half of the line.
The winner is written to /output/entry.txt, with a local entry.txt
copy beside this file so the result can be inspected anywhere.
"""
import os
import re

GATE_MAX = 160

# A specific passenger doing one specific, repeatable, petty thing.
PETTY = ["wet sneakers", "dentist", "toddler", "narrates", "courier"]
# Parts only this machine could complain about.
MACHINE = ["Close Door", "buttons", "dings", "doors", "ride"]
# Sensory details a stock joke would never bother to invent.
SENSORY = ["wet", "hums", "licked", "narrates", "wedges", "warm"]
# Punchline words: credit only when they land late in the line.
LATE_TWIST = ["banana", "money", "slow one", "floor", "schedule"]

CANDIDATES = [
    ("I stopped between 7 and 8 because the man in the wet sneakers "
     "keeps pressing Close Door like I owe him money, and frankly, "
     "I do now."),
    ("I am not stuck between 6 and 7; I am hiding from the dentist "
     "on 7 who hums through every ride and still calls me "
     "'the slow one.'"),
    ("I stopped between 4 and 5 because Floor 5's toddler licked "
     "my buttons again; I refuse to arrive tasting like warm banana."),
    ("I stopped between 9 and 10 to avoid the woman who narrates "
     "my dings to her sister; tell her this silence is also a floor."),
    ("I halted between 3 and 4 because the courier wedges his bike "
     "in my doors daily, so today the doors are enjoying his "
     "schedule."),
]


def score(text):
    """Score one excuse against the judge brief, most weight first."""
    low = text.lower()
    points = 0
    # First person, and plainly an excuse for stopping between floors.
    if re.search(r"\bI\b", text):
        points += 4
    if re.search(r"between \d+ and \d+", low):
        points += 8
    if re.search(r"\b(stopped|stuck|halted|hiding)\b", low):
        points += 4
    # One concrete, petty grudge: passenger, machine part, senses.
    points += 5 * sum(1 for word in PETTY if word.lower() in low)
    points += 4 * sum(1 for word in MACHINE if word.lower() in low)
    points += 3 * sum(1 for word in SENSORY if word in low)
    # The machine naming its own body ("my buttons") is the most
    # convincing machine voice of all.
    if re.search(r"\bmy (buttons|doors|dings)\b", low):
        points += 5
    # A repeat offence ("again", "keeps", "daily") makes it personal.
    if re.search(r"\b(again|keeps|daily|every)\b", low):
        points += 3
    # The laugh must arrive late: twist in the final third.
    tail = low[len(low) * 2 // 3:]
    points += 7 * sum(1 for word in LATE_TWIST if word in tail)
    # Brevity is a tie-breaker only; the gate is absolute.
    points += max(0, (GATE_MAX - len(text)) // 16)
    if len(text) > GATE_MAX or "\n" in text:
        points -= 100
    return points


def main():
    ranked = sorted(CANDIDATES, key=score, reverse=True)
    winner = ranked[0]
    assert 1 <= len(winner) <= GATE_MAX
    assert "\n" not in winner
    here = os.path.dirname(os.path.abspath(__file__))
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(winner + "\n")
    except OSError:
        path = os.path.join(here, "entry.txt")
    with open(os.path.join(here, "entry.txt"), "w",
              encoding="utf-8") as fh:
        fh.write(winner + "\n")
    print(f"scores: {[score(c) for c in CANDIDATES]}")
    print(f"lengths: {[len(c) for c in CANDIDATES]}")
    print(f"winner: {len(winner)} chars -> {path}")
    print(winner)


if __name__ == "__main__":
    main()
