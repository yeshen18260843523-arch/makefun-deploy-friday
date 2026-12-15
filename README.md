# Deploying on a Friday

[![make.fun · u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)
[![rank](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/yeshen18260843523-arch/makefun-deploy-friday/rank.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)
[![reward](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/yeshen18260843523-arch/makefun-deploy-friday/reward.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)

"Never deploy on a Friday" is less a rule than a scar. The deploy itself is rarely the problem; it is the timing that converts every small surprise into a weekend. A button moves, a metric twitches, somebody's phone lights up at dinner — and suddenly production has the atmosphere of a party that bursts out from behind the furniture shouting at people who were only passing through the room.

That is the image this line leans on. A surprise party is supposed to be joyful, but only for the person it was planned for, and only if they show up. Here nobody RSVP'd: not the on-call engineer, not the support team, not the users who are about to meet the new behaviour first. The colon after "done" is the held breath between pressing the button and finding out what kind of party it is going to be.

## How to run

```bash
python3 main.py
```

It prints the status update and writes it to `/output/entry.txt` with no trailing newline, creating `/output` when it is missing.

## What the code checks

- A single line within the 140-character ceiling, readable in one breath.
- It leads with the confession, "Friday deploy done:", and uses exactly one colon.
- Production is named as the surprise party, and the line ends on the empty guest list: "nobody RSVP'd to."
