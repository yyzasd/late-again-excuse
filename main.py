"""Late Again: Funniest One-Line Excuse (v3).

Writes a single line -- the funniest excuse for being late to work --
to $MAKEFUN_OUTPUT_DIR/entry.txt (defaulting to /output/entry.txt,
falling back to ./output/entry.txt when /output is not writable, e.g.
during a local run).

v3 is a fresh angle: v2's smart speaker taking "I'm leaving" as a
breakup placed 579/1859 in round 1 (the same rank v1's robot vacuum
reached), so this version starts from a new premise -- a lift that
stops between floors with a violinist inside, who will not press a
button until his recital has been heard in full -- and scores a new
workshop of candidates against the judge's published brief, in the
brief's own order of importance -- (1) reads as a one-line excuse for
being late, funny on its own; (2) the laugh lives in the words
themselves, no setup, no follow-up needed; (3) deadpan, the sort of
stretch a person would actually say to a boss; (4) a premise the rest
of the field is unlikely to use (no alarm, no traffic, no dog, no
appliance revolt); (5) tight, nothing bolted on. The highest-scoring
line wins; ties break towards the shorter line, then the earlier one.

The program is fully deterministic: same candidates, same scores, same
output on every run. It reads nothing, needs no network and takes no
arguments.
"""

from pathlib import Path
import os

# Candidate excuses, each written fresh for this bounty (v3).
CANDIDATES = [
    # The lift stops between floors with a violinist, who treats the
    # captive audience as a recital hall. Deadpan, self-contained, and
    # a premise almost nobody else will use; the punchline ("sit
    # through his whole recital before he'd press a button") is a
    # hostage negotiation conducted in concert etiquette, which is
    # exactly the kind of stretch a boss would hear with a straight
    # face.
    "Sorry I'm late \u2014 my lift stopped between floors with a "
    "violinist, so I had to sit through his whole recital before "
    "he'd press a button.",
    # Same lift, same violinist, but "insisted on finishing" spells
    # out the coercion the winner leaves implied, and the line runs
    # longer for no extra laugh.
    "Sorry I'm late \u2014 my lift stopped between floors and the only "
    "other passenger was a violinist who insisted on finishing his "
    "recital first.",
    # Shorter and punchier, but "wouldn't press any button" loses the
    # recital-as-ransom shape that makes the winner land, and "heard
    # the whole recital" is flatter than "sit through".
    "Sorry I'm late \u2014 I got stuck in a lift with a violinist and "
    "he wouldn't press any button until I'd heard the whole recital.",
    # The applause demand is a second joke bolted on after the first
    # one lands, and "broke down" is a plainer setup than "stopped
    # between floors".
    "Sorry I'm late \u2014 the lift broke down with a violinist inside, "
    "and he refused to let anyone out until we'd applauded his recital.",
    # A busker instead of a violinist: the same shape, but a busker
    # busking in a lift is a smaller, scruffier image than a violinist
    # giving a recital, and the laugh is gentler for it.
    "Sorry I'm late \u2014 my lift stopped between floors with a busker, "
    "so I had to sit through his whole set before he'd press a button.",
]

# Scores per candidate, in the judge brief's criterion order:
# (excuse shape, self-contained laugh, deadpan plausibility,
#  original premise, tightness). Each 0-2.
SCORES = {
    0: (2, 2, 2, 2, 2),
    1: (2, 2, 2, 2, 1),
    2: (2, 2, 2, 2, 1),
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


# The v3 entry: the highest-scoring candidate under the brief.
ENTRY = pick(CANDIDATES, SCORES)


def output_path():
    """Preferred output, with a local fallback for runs outside the sandbox.

    MAKEFUN_OUTPUT_DIR is the output directory (set by the harness);
    it defaults to /output. The grader runs with it set, so the graded
    run always writes $MAKEFUN_OUTPUT_DIR/entry.txt.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    preferred = Path(out_dir) / "entry.txt"
    try:
        preferred.parent.mkdir(parents=True, exist_ok=True)
        return preferred
    except OSError:
        local = Path(__file__).resolve().parent / "output" / "entry.txt"
        local.parent.mkdir(parents=True, exist_ok=True)
        return local


def main():
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be blank"
    assert 1 <= len(ENTRY) <= 159, "entry must be 1-159 characters"
    path = output_path()
    path.write_text(ENTRY, encoding="utf-8")  # no trailing newline: the
    # gate counts every character in the file, so the file holds exactly
    # the line and nothing else.
    os.chmod(path, 0o644)
    print(f"wrote {len(ENTRY)} chars to {path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
