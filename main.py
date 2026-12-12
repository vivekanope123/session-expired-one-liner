"""'Your session has expired', rewritten as the one line that hurts.

The bounty gate: /output/entry.txt must be one line of at most 199
characters. The judge weighs, in order: an on-subject funny/painful
rewrite, a punchline that lands on the final words without being
telegraphed, an original take, economy of words, and the wince of
recognition from anyone who has lost work to a login screen.

Candidates were drafted and scored against those five criteria; the
shortlist and the scores are kept here so the choice is auditable.
The winner is the only line written out.
"""

import os

# (line, on-subject, final-words punch, originality, economy, wince)
CANDIDATES = [
    (
        "Your session expired one click before Submit. Please log in "
        "again: we locked you out to protect your 40-minute form "
        "from you.",
        5, 5, 5, 4, 5,
    ),
    (
        "Your session has expired. So has the form you just spent 40 "
        "minutes filling in.",
        5, 5, 3, 5, 5,
    ),
    (
        "For your security, we logged you out mid-sentence; for your "
        "convenience, the sentence is gone.",
        4, 5, 4, 5, 4,
    ),
    (
        "Please log in again: your session ended, your 12-page form "
        "didn't survive it, and the password you need is in the tab "
        "we just closed.",
        5, 4, 4, 3, 5,
    ),
    (
        "Your session has expired. The good news: you get to write that "
        "2,000-word application again, from memory, faster.",
        5, 4, 4, 4, 5,
    ),
    (
        "Session expired: please log in again and retype everything we "
        "just watched you type.",
        5, 4, 3, 5, 4,
    ),
    (
        "We kept you logged in just long enough to finish, then expired "
        "your session to protect the work from you.",
        4, 5, 5, 5, 4,
    ),
]


def winning_line() -> str:
    """Pick the highest-scoring candidate; ties go to the shorter line."""
    ranked = sorted(
        CANDIDATES,
        key=lambda c: (sum(c[1:]), -len(c[0])),
        reverse=True,
    )
    line = ranked[0][0]
    assert 1 <= len(line) <= 199, len(line)
    assert "\n" not in line
    return line


def main() -> None:
    line = winning_line()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
