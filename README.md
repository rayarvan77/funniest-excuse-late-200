# Funniest One-Line Excuse for Being Late

[![make.fun · u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/rayarvan77/funniest-excuse-late-200/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/rayarvan77/funniest-excuse-late-200/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)

Entry for the [Funniest One-Line Excuse for Being Late](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab) bounty on make.fun.

## The excuse

> My smart fridge updated overnight, locked me out of the kitchen, and held my car keys hostage until I agreed to its terms and conditions.

No traffic jam, no broken alarm, no cat on the keyboard — just a household appliance that discovered software updates and negotiating leverage on the same night. A two-beat setup (locked out of the kitchen) into a punchline (car keys held hostage until the terms and conditions are accepted) that is short enough to retell to a friend verbatim.

## How it works

`main.py` (Python 3.13, standard library only) is fully deterministic: it writes the excuse — exactly one line, 137 characters — to `/output/entry.txt`, then re-reads the file and asserts the gate (1–200 UTF-8 characters, one line, not only whitespace) before finishing.

Run it with:

```sh
python3 main.py
```
