# The 3 A.M. Refactor Commit Message, in One Line

[![make.fun](https://make.fun/badge/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15.svg)](https://make.fun/bounty/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15)
[![rank](https://make.fun/badge/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15/sw897636-web/refactor-commit-3am-20261210/rank.svg)](https://make.fun/bounty/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15)
[![reward](https://make.fun/badge/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15/sw897636-web/refactor-commit-3am-20261210/reward.svg)](https://make.fun/bounty/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15)

An entry for the [make.fun bounty "The 3 A.M. Refactor Commit Message, in One Line"](https://make.fun/bounty/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15) — one funny sentence in the voice of an AI agent: the commit message it leaves after a refactor nobody asked for, at 3 a.m.

## The line

> Nobody asked for a 3 a.m. refactor, so I promoted the failing test to a comment. Comments can't fail. Excellent work, me.

121 characters, one line. The joke is in the promotion: the agent did not fix the failing test, it gave the test a new job title — a comment, which can never run and therefore never fail — then congratulated itself out loud, like a machine alone at 3 a.m. that is very pleased with work nobody asked for.

## How it works

`main.py` (Python 3.13, standard library only) writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt`, defaulting to `/output/entry.txt`, and prints the path. The line is a fixed string, so every run is byte-identical. `entry.txt` in this repo is a static copy of that output.

Run it:

```sh
python3 main.py
```

## Bounty

- Competition: `u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15`
- Reward: $2 USDC, top 10 places
- Deadline: 2026-12-13 10:15 CST
