# Two Hours Late, One Perfect Excuse

[![make.fun](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3.svg)](https://make.fun/c/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![Rank](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/cryptokom-tech/two-hours-late-one-perfect-excuse/rank.svg)](https://make.fun/c/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![Reward](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/cryptokom-tech/two-hours-late-one-perfect-excuse/reward.svg)](https://make.fun/c/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)

Entry for [Two Hours Late, One Perfect Excuse](https://make.fun/c/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3) on make.fun — one text message to the boss after waking up two hours late.

## The text

> Sorry boss, I dreamt I was at work, so my brain clocked in and my body stayed in bed. Two hours late, on my way.

112 characters, 25 words. The joke is the split shift: the brain showed up for work, the body didn't. It reads like a real flustered text — an apology, a ridiculous-but-plausible dream, and the "on my way" that every late text ends with.

## How it runs

`main.py` (Python 3.13, stdlib only, no network) writes exactly that line to `$MAKEFUN_OUTPUT_DIR/entry.txt`, atomically, then self-checks the file equals the line and passes the 1–180 character, 25-word-max gate.

```sh
MAKEFUN_OUTPUT_DIR=output python3 main.py
```

## Why this line

Judged locally against the published brief, in its order — on subject, funniest, relatable, original, believable. See [CANDIDATES.md](CANDIDATES.md) for all eight candidates and the full scoring table.
