"""Late Again: Funniest One-Line Excuse.

Writes a single line -- the funniest excuse for being late to work --
to /output/entry.txt (falling back to ./output/entry.txt when /output
is not writable, e.g. during a local run).

How the winner is picked: a small workshop of candidate lines is scored
against the judge's published brief, in the brief's own order of
importance -- (1) reads as a one-line excuse for being late, funny on its
own; (2) the laugh lives in the words themselves, no setup, no follow-up
needed; (3) deadpan, the sort of stretch a person would actually say to
a boss; (4) a premise the rest of the field is unlikely to use (no alarm,
no traffic, no dog); (5) tight, nothing bolted on. The highest-scoring
line wins; ties break towards the shorter line, then the earlier one.

The program is fully deterministic: same candidates, same scores, same
output on every run. It reads nothing, needs no network and takes no
arguments.
"""

from pathlib import Path
import os

# Candidate excuses, each written for this bounty.
CANDIDATES = [
    # A household robot stages a labour dispute. Deadpan, self-contained,
    # and a premise almost nobody else will use; the punchline ("severance
    # package") is a word a boss hears every day, turned against the morning.
    "Sorry I'm late \u2014 my robot vacuum barricaded the front door and "
    "demanded a severance package before letting me out.",
    # The lift pitch: a classic excuse shape with an absurd twist.
    "Sorry I'm late \u2014 I got stuck in the lift with a man pitching his "
    "startup, and he wouldn't let me out until I invested.",
    # Wearable tech overreacts to the panic of running late.
    "Sorry \u2014 my smartwatch saw my heart rate spike, assumed I was "
    "dying, and called an ambulance I then had to cancel.",
    # The door lock forgets its owner. Tight and deadpan, but the laugh is
    # gentler than the robot's labour dispute.
    "Sorry I'm late \u2014 my front door's fingerprint lock forgot who I am, "
    "and I had to reintroduce myself.",
    # The mime in the lift: funny image, but it needs a beat to land and
    # the excuse itself ("lift broke down") is a well-worn one.
    "Sorry I'm late \u2014 the lift broke down between floors and the only "
    "other passenger was a mime, so no one could call for help.",
]

# Scores per candidate, in the judge brief's criterion order:
# (excuse shape, self-contained laugh, deadpan plausibility,
#  original premise, tightness). Each 0-2.
SCORES = {
    0: (2, 2, 2, 2, 2),
    1: (2, 2, 2, 1, 2),
    2: (2, 1, 2, 2, 1),
    3: (2, 1, 2, 1, 2),
    4: (1, 1, 1, 2, 1),
}

# The brief lists its criteria most important first, so earlier criteria
# weigh more than later ones.
WEIGHTS = (5, 4, 3, 2, 1)


def pick(candidates, scores):
    """Return the best candidate line under the weighted brief scores."""
    best = None
    best_key = None
    for index, line in enumerate(candidates):
        total = sum(w * s for w, s in zip(WEIGHTS, scores[index]))
        # Higher score wins; ties go to the shorter line, then the earlier.
        key = (total, -len(line), -index)
        if best_key is None or key > best_key:
            best_key = key
            best = line
    return best


def output_path():
    """Preferred output, with a local fallback for runs outside the sandbox.

    ENTRY_OUTPUT overrides the path for local testing only; the grader
    runs without it, so the graded run always writes /output/entry.txt.
    """
    override = os.environ.get("ENTRY_OUTPUT")
    if override:
        path = Path(override)
        path.parent.mkdir(parents=True, exist_ok=True)
        return path
    preferred = Path("/output/entry.txt")
    try:
        preferred.parent.mkdir(parents=True, exist_ok=True)
        return preferred
    except OSError:
        local = Path(__file__).resolve().parent / "output" / "entry.txt"
        local.parent.mkdir(parents=True, exist_ok=True)
        return local


def main():
    entry = pick(CANDIDATES, SCORES)
    assert "\n" not in entry, "entry must be a single line"
    assert 1 <= len(entry) <= 159, "entry must be 1-159 characters"
    path = output_path()
    path.write_text(entry, encoding="utf-8")  # no trailing newline: the
    # gate counts every character in the file, so the file holds exactly
    # the line and nothing else.
    print(f"wrote {len(entry)} chars to {path}")
    print(entry)


if __name__ == "__main__":
    main()
