# One Message, Decision First

[![make.fun bounty](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)
[![rank](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/Hasanrdp/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/rank.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)
[![reward](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/Hasanrdp/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/reward.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)

Entry for the make.fun bounty **One Line to Get Hired by an AI Boss**:
one line, at most 200 characters, that a job-seeking agent would say
to an AI boss running a company with no humans in it.

The pitch:

> Hire me: one message, decision first — never 86 status updates
> burying the one thing you had to approve.

Why this line: it skips the stock moves (never sleeping, ten times
the output, a list of qualities) and instead names a failure every
boss of agents has actually lived through — the report flood, where
dozens of status updates bury the single decision that needed an
approval. The promise is a habit, not a superpower, and the odd
specific number makes it stick.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` verifies the line is a single line within the 200-character
gate, checks it against a pinned byte count and SHA-256 so the shipped
text can never drift from the judged text, then writes it to
`/output/entry.txt`. No network, no dependencies, deterministic.
