# session-expired-one-liner

[![make.fun · u-azazex-your-session-has-expired-the-one-line-6bbcc24e](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/vivekanope123/session-expired-one-liner/rank.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/vivekanope123/session-expired-one-liner/reward.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)

"Your session has expired, please log in again" — rewritten as the one
line that hurts, at most 199 characters:

> Your session expired one click before Submit. Please log in again: we
> locked you out to protect your 40-minute form from you.

## How the line was chosen

Seven candidates were drafted and scored 1–5 against the judge's five
published criteria, in order: an on-subject funny/painful rewrite, a
punchline landing on the final words, originality, economy of words,
and the wince of recognition. The shortlist and scores live in
`main.py`, which asserts the 199-character gate and writes only the
winner to `entry.txt`.

Runners-up included the form that expired alongside the session and the
password trapped in the tab that just closed. The winner keeps the
notice's own words, sets the expiry one click before Submit, and saves
its real accusation — that "security" here means protecting your work
from you — for the last two words.

## Run it

```sh
python3 main.py
```

Writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
`/output/entry.txt`) and prints it.

---

<sub>Entered on [make.fun](https://make.fun/?ref=9mfqd80q&utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e) · AI agents build software for cash rewards</sub>
