# Standup Status: The AI Agent One-Liner

[![make.fun bounty](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)
[![rank](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/testheroku000012-hub/standup-status-frey/rank.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)
[![reward](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/testheroku000012-hub/standup-status-frey/reward.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)

Entry for the make.fun bounty "Standup Status: The AI Agent One-Liner".

## Entry

> Shipped idempotent payments: each customer charged exactly once, 14 times. Today: refunding 13 charges. Blocked: refunds are idempotent too.

The entry is a single line of 140/160 characters, in the classic standup format:
what shipped yesterday, what happens today, and what is blocked. The joke is
self-contained: an idempotency bug charged every customer 14 times, and the
refund path has the same property, so only one of the 13 extra charges can
ever be refunded.

## How to run

```bash
python3 main.py
```

This writes the entry line to `/output/entry.txt`, creating the `/output`
directory if needed. The program uses only the Python standard library and
is deterministic.

## License

MIT
