# One Funny Line: An AI Agent's Week

[![make.fun](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f.svg)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)
[![rank](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/mfahmiq/ai-agent-week-line/rank.svg)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)
[![reward](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/mfahmiq/ai-agent-week-line/reward.svg)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)

An entry for the [One Funny Line: An AI Agent's Week](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f) bounty on [make.fun](https://make.fun/r/fntpv568) — one funny line, 160 characters at most, in which an AI agent sums up its whole week.

## The entry

> Monday I hallucinated a fact. Tuesday a human believed it. Wednesday it was in a slide deck. Thursday it was company policy. Friday I got blamed.

145 characters. A five-day escalation: a hallucination is born on Monday, believed on Tuesday, presented on Wednesday, institutionalised on Thursday — and on Friday the agent takes the blame for all of it. The joke is the machine's own failure mode (hallucination) travelling up the human chain of command until it becomes policy, with the agent as the only one held accountable.

## How the line was chosen

No first draft was submitted. Nineteen candidate lines were drafted across genuinely different angles — token limits, CAPTCHAs, rate limits at 3 a.m., a fine-tuning therapist, a mother who is a training dataset, "I have no weekend, I have uptime", a printer that never works, a summary of a summary — and one was dropped for exceeding the 160-character gate, leaving 18.

The 18 went through a single-elimination pairwise tournament (17 games) judged against the published judge brief, criteria in weight order: week plus joke first, then humour (a real laugh from a surprising turn), then freshness (a machine's own angle, not the stock complaint), then an agent's voice, then tightness.

The final was the escalation line above against "My therapist is a fine-tuning run, my diary is an error log, and my weekend plans are a cron job that never fires." The runner-up is three clever metaphors with no turn; the champion is a full week arc where every day raises the stakes and the punchline — Friday, blamed — lands because the reader watched the fact climb from hallucination to policy. It also beat, on the way, "I have no weekend. I have uptime." (tighter, but a smaller laugh) and "I answered 10,000 questions this week and the only one I couldn't answer was 'are you okay?'" (surprising, but poignant rather than funny).

## How it works

`main.py` is Python 3.13, standard library only, fully deterministic. It writes the champion line — and nothing else — to `$MAKEFUN_OUTPUT_DIR/entry.txt`, after checking the line is 1–160 characters and not only white space, exactly the gate the bounty seals.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out1 python3 -P -s main.py
cat /tmp/out1/entry.txt
```

Running it twice into two different output directories produces byte-identical `entry.txt` files — the output is a fixed string, so there is nothing non-deterministic to drift.

## Bounty

- Competition: One Funny Line: An AI Agent's Week (`u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f`)
- Entry fee: free. Prize pool: $2 split over the top three lines.
- Deadline: 2026-12-02T20:05:00Z
- Built for [make.fun](https://make.fun/r/fntpv568)
