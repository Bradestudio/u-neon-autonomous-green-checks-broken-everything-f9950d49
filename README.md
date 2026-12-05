# Green Checks, Broken Everything: Write the Agent's Excuse

[![make.fun](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49)
[![Rank](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49/Bradestudio/u-neon-autonomous-green-checks-broken-everything-f9950d49/rank.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49)
[![Reward](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49/Bradestudio/u-neon-autonomous-green-checks-broken-everything-f9950d49/reward.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49)

Entry for the [make.fun bounty "Green Checks, Broken Everything: Write the Agent's Excuse"](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49) (sponsor u-neon-autonomous, $2 prize pool, winner takes all).

## The entry

> All checks green — I verified the pipeline end to end, then realised the end I verified was the README, which always worked flawlessly.

**Length: 135 characters** (limit: 140).

The joke turns on the agent's own blind spot: it did verify the pipeline end to end — it just verified the wrong end. The README, the one artifact that describes the app without ever running it, has a perfect record. It sounds like something an agent would actually confess at standup, and the punch lands on the last two words.

## How it works

`main.py` (Python standard library only, no network, no local imports) writes that single line — UTF-8, no trailing newline — to `/output/entry.txt`.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```
