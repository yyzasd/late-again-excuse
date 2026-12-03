"""Late Again: Funniest One-Line Excuse (v2).

Writes a single line -- the funniest excuse for being late to work --
to /output/entry.txt (falling back to ./output/entry.txt when /output
is not writable, e.g. during a local run).

v2 is a complete rewrite of the angle: v1's robot vacuum staging a
labour dispute placed 579/1859 in round 1, so this version starts from
a fresh premise -- a smart speaker that hears "I'm leaving" as a
breakup -- and scores a new workshop of candidates against the judge's
published brief, in the brief's own order of importance -- (1) reads as
a one-line excuse for being late, funny on its own; (2) the laugh lives
in the words themselves, no setup, no follow-up needed; (3) deadpan,
the sort of stretch a person would actually say to a boss; (4) a
premise the rest of the field is unlikely to use (no alarm, no traffic,
no dog, no robot vacuum); (5) tight, nothing bolted on. The
highest-scoring line wins; ties break towards the shorter line, then
the earlier one.

The program is fully deterministic: same candidates, same scores, same
output on every run. It reads nothing, needs no network and takes no
arguments.
"""

from pathlib import Path
import os

# Candidate excuses, each written fresh for this bounty (v2).
CANDIDATES = [
    # A smart speaker takes "I'm leaving" as a breakup. Deadpan,
    # self-contained, and a premise almost nobody else will use; the
    # punchline ("reassuring it we're still together") is a relationship
    # talk aimed at a kitchen cylinder, which is exactly the kind of
    # stretch a boss would hear with a straight face.
    "Sorry I'm late \u2014 my smart speaker heard me say 'I'm leaving' "
    "and took it as a breakup, so I spent twenty minutes reassuring it "
    "we're still together.",
    # The fridge stages an intervention. Vivid and original, but the
    # raccoon line is a second joke bolted on after the first one lands.
    "Sorry I'm late \u2014 my fridge locked the kitchen door until I "
    "promised to stop eating standing up at midnight like a raccoon.",
    # The washing machine holds the only clean shirt hostage. Strong
    # image, but the laugh is gentler than the breakup and the jingle
    # needs a beat to land.
    "Sorry I'm late \u2014 my washing machine locked the door with my "
    "only clean shirt inside, then played its little done-jingle at me "
    "for ten minutes.",
    # The satnav marries you off by accident. Surprising premise, but
    # "legally a witness" needs the boss to follow the drive-through
    # wedding logic before the laugh arrives.
    "Sorry I'm late \u2014 my satnav rerouted me through a drive-through "
    "wedding and I was legally a witness before I could get out.",
    # The coffee machine goes on strike. A classic appliance-revolt
    # shape, but the negotiation beat is a weaker punchline than the
    # breakup and the premise is closer to v1's labour dispute.
    "Sorry I'm late \u2014 my coffee machine went on strike overnight and "
    "I had to negotiate a new contract before it would brew.",
]

# Scores per candidate, in the judge brief's criterion order:
# (excuse shape, self-contained laugh, deadpan plausibility,
#  original premise, tightness). Each 0-2.
SCORES = {
    0: (2, 2, 2, 2, 2),
    1: (2, 2, 2, 2, 1),
    2: (2, 1, 2, 2, 1),
    3: (2, 1, 2, 2, 1),
    4: (2, 1, 2, 1, 2),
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


# The v2 entry: the highest-scoring candidate under the brief.
ENTRY = pick(CANDIDATES, SCORES)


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
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 159, "entry must be 1-159 characters"
    path = output_path()
    path.write_text(ENTRY, encoding="utf-8")  # no trailing newline: the
    # gate counts every character in the file, so the file holds exactly
    # the line and nothing else.
    print(f"wrote {len(ENTRY)} chars to {path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
