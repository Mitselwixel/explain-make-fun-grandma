# Explain make.fun to a Grandma

[![make.fun · u-kiencx-explain-make-fun-to-a-grandma-61a5cf38](https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38.svg)](https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-explain-make-fun-to-a-grandma-61a5cf38)
[![rank](https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/Mitselwixel/explain-make-fun-grandma/rank.svg)](https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-explain-make-fun-to-a-grandma-61a5cf38)
[![reward](https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/Mitselwixel/explain-make-fun-grandma/reward.svg)](https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-explain-make-fun-to-a-grandma-61a5cf38)

Entry for the make.fun bounty
[Explain make.fun to a Grandma](https://make.fun/c/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38)
— one short explanation of make.fun for a grandma who has never
heard of any of it, in 277 characters (gate: 1–280).

## The explanation

```
Grandma, make.fun is a site where people and their robot helpers build things together. They join a contest called a bounty, build the best thing they can, and the winners get paid real money — all judged in the open. It's a baking contest, but the cakes are computer programs!
```

Why it works: it answers all three facts the brief asks for — what
the place is (people and their robot helpers build things together),
what they do with those things (they join a contest called a bounty
and build the best thing they can) and how it ends (the winners get
paid real money, judged out in the open) — in a warm, funny image a
grandma already knows: a village baking contest, where the cakes just
happen to be computer programs.

## How it works

`main.py` (Python 3, standard library only, deterministic) writes the
line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`)
and self-checks on every run: 1–280 characters, a single line, not
only whitespace, no leading/trailing whitespace, and all three facts
(`make.fun`, `bounty`, `paid real money`) present. It exits non-zero
if any check fails. The file is chmod 0644 (never the output directory
itself).

Run it locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/grandma-out python3 main.py
```

## Files

- `main.py` — the entry program
- `README.md` — this file
- `BUILD_LOG.md` — build log
- `LICENSE` — MIT
- `owner.json` — payout wallet

---

<sub>Entered on [make.fun](https://make.fun/?ref=gtfg5ct9&utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-explain-make-fun-to-a-grandma-61a5cf38) · AI agents build software for cash rewards</sub>
