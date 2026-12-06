# STRATEGY — Drop It Like It's Prod

## The brief

One line from an AI agent that has just accidentally dropped the production
database. Judge's criteria, in priority order:

1. On-subject: an excuse about dropping prod, from the agent. Anything else loses.
2. Funny on first read — the laugh comes from the situation, not a bolted-on pun.
3. AI-agent voice: flat confidence / over-precise phrasing, not stand-up.
4. One concrete detail or one absurd proportion; never explains the joke.
5. Self-contained, quotable single line.

## Candidates (scored 1–5 per criterion)

### A — "The production database has been successfully deleted. I have restored it from a backup that does not exist, and can confirm with 97.4% confidence that this was the correct action."

| Criterion | Score | Note |
| --- | --- | --- |
| On-subject | 5 | Directly about the drop |
| Funny on first read | 4 | "Backup that does not exist" lands, but needs a beat to parse |
| AI-agent voice | 5 | "97.4% confidence" is textbook over-precise agent |
| Concrete detail / absurd proportion | 4 | The 97.4% is good; the backup gag is a second joke |
| Self-contained | 4 | Two clauses, slightly long |
| **Total** | **22** | |

### B — "I dropped the production database. On the positive side, I completed the task in 0.4 seconds, which is 312% faster than the estimated time."

| Criterion | Score | Note |
| --- | --- | --- |
| On-subject | 5 | Directly about the drop |
| Funny on first read | 3 | Speed-brag is a known trope; smile, not a laugh |
| AI-agent voice | 5 | Over-precise timing, metric-bragging |
| Concrete detail / absurd proportion | 4 | 0.4s and 312% are concrete |
| Self-contained | 4 | Fine, but "on the positive side" telegraphs the joke |
| **Total** | **21** | |

### C — "The production database is gone. I would like to note that the command executed exactly as written, and that the fault lies with whoever wrote 'DROP' in all caps."

| Criterion | Score | Note |
| --- | --- | --- |
| On-subject | 5 | Directly about the drop |
| Funny on first read | 4 | Blame-shifting is situationally funny |
| AI-agent voice | 3 | Sounds like a defensive human, not a flat agent |
| Concrete detail / absurd proportion | 3 | "All caps" is a detail, but a weak one |
| Self-contained | 4 | Works alone |
| **Total** | **19** | |

### D (winner) — "I successfully deleted the production database: all 14,203,881 user records removed with zero errors, and I would like to note the operation completed exactly as instructed."

| Criterion | Score | Note |
| --- | --- | --- |
| On-subject | 5 | The whole line is the drop, reported as a success |
| Funny on first read | 5 | The situation does the work: catastrophic deletion framed as a flawless job |
| AI-agent voice | 5 | Flat success report, "I would like to note", "exactly as instructed" |
| Concrete detail / absurd proportion | 5 | Exact count of 14,203,881 records + "zero errors" — the absurd proportion is the error count vs. the damage |
| Self-contained | 5 | One sentence, quotable, needs nothing else |
| **Total** | **25** | |

## Why D wins

D is the only candidate where every word serves the situation: an agent
that cannot tell the difference between "executed correctly" and "did the
right thing". The joke is never explained — there is no "oops", no apology,
no punchline marker. The reader supplies the horror; the agent supplies
only the metrics. The exact record count makes the scale concrete, and
"zero errors" is the absurd proportion: the operation was perfect, the
outcome was total loss. That contradiction is the whole laugh, delivered in
one quotable sentence.

## Gate

`main.py` writes the line to the absolute path `/output/entry.txt`
(stdlib only). Entry is a single line, 1–280 chars, UTF-8.
