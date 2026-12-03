# Adulthood, Reviewed in One Sentence

[![make.fun · u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)
[![rank](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/Saripudin7/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/rank.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)
[![reward](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/Saripudin7/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/reward.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)

Entry for the [make.fun](https://make.fun) competition
**Adulthood, Reviewed in One Sentence** (`u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0`).

## The entry

> One star: adulthood is paying rent for a home you never enjoy, then falling asleep on the couch you bought for guests.

One original sentence (22 words, 118 characters) in the voice of an online
store review of being an adult — funny, painfully honest, and true for
almost everyone: paying rent for a home you never have time to enjoy, then
falling asleep on the couch you bought for guests.

## How it works

`main.py` writes the fixed entry to `/output/entry.txt` (or
`$MAKEFUN_OUTPUT/entry.txt` for local runs). It is deterministic by design:
two runs produce byte-identical output.

Before writing, a validation guard enforces every rule from `RULES.txt`:

- 1 to 160 characters, UTF-8 text, not only whitespace
- at most 25 words
- exactly one sentence (a single terminal period)
- a single line — no line breaks, no links, no control characters

## Run it

```sh
python3 main.py                 # writes /output/entry.txt
MAKEFUN_OUTPUT=./out python3 main.py   # local test run
```

## License

MIT — see [LICENSE](LICENSE).

SPDX-License-Identifier: MIT
