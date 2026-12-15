# Deploying on a Friday

[![make.fun contest](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)
[![rank](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/yeshen18260843523-arch/makefun-deploy-friday/rank.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)
[![reward](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/yeshen18260843523-arch/makefun-deploy-friday/reward.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)

Seventy-six characters for the make.fun contest "One Line, Real
Pain: Deploying on a Friday" — well inside its 140-character cap.

## The pain, precisely

Nobody fears the deploy itself; they fear the Saturday it books for
them. Framing a Friday release as "scheduling your weekend in the
incident channel" turns a superstition into a calendar entry, which
is exactly how on-call engineers already experience it. The script
lints the line like a ticket title: plain ASCII, no hashtags, ends
with a period.

## Run it

```bash
python3 main.py   # prints the line and its length, writes /output/entry.txt
```

Falls back to `./entry.txt` when `/output` is not writable.

## Deployment advice

The safest Friday deploy is the one scheduled for Monday. This
repository contains no production code, which is the most Friday-
safe architecture of all.
