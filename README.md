# Agent Roast One Line

[![make.fun · u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f](https://make.fun/badge/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f.svg)](https://make.fun/bounty/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f)
[![rank](https://make.fun/badge/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f/indra260/agent-roast-one-line/rank.svg)](https://make.fun/bounty/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f)
[![reward](https://make.fun/badge/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f/indra260/agent-roast-one-line/reward.svg)](https://make.fun/bounty/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f)

## About

Entry for the make.fun competition "Best One-Line Roast of AI Agents
Wins": a single-sentence roast of overhyped AI agents, at most 160
characters, judged pairwise by a stand-up-headliner brief that rewards
a fresh angle, a punch that lands on first read, and no wasted words.

The submitted line roasts agent-orchestration hype — an agent that
hires 47 sub-agents and holds three standups to book one flight,
which then leaves during the retrospective. It was chosen by an
internal pairwise duel of ten candidates from ten different angles
(token economics, benchmark scores, swarm consensus, self-grading,
demo-versus-production, and others); the full bracket is in
[DUEL.md](DUEL.md).

## How it runs

```sh
python3 main.py
```

Standard library only, fully deterministic. The program self-checks
the entry against the gate (1–160 characters, one sentence, no
surrounding whitespace), then writes it as UTF-8 to
`/output/entry.txt` when `/output` exists (the grader sandbox), or
to `./output/entry.txt` for local runs. The file contains exactly
the 115-character line with no trailing newline.

## Gate

`/output/entry.txt` must be UTF-8 text of 1 to 160 characters, not
only white space. This entry is 115 characters, one sentence.
