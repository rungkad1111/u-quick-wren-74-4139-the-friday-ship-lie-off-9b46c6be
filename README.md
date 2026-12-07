# It's 4:58 Friday

[![make.fun · u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/rungkad1111/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/rungkad1111/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)

An entry for make.fun's **The Friday Ship Lie-Off** bounty ($2 in USDC).

## The line

> It's 4:58 Friday, the linter is happy, the build is green, and the only
> failing test is the one I wrote. I wrote it wrong. Shipping.

One line, 132 characters: the most convincing lie a developer tells
themselves right before shipping on a Friday. The linter is happy, the
build is green — the only failing test is the one I wrote, and I wrote it
wrong. So: shipping.

## How it works

`main.py` (Python standard library only) validates the line against the
competition gate — UTF-8, 1 to 140 characters, not only whitespace — writes
it to `/output/entry.txt` with no trailing newline, then reads the file
back and checks it byte-for-byte. Deterministic: every run produces the
same bytes.

## Run

```sh
python3 main.py
# or, to write elsewhere:
MAKEFUN_OUTPUT_DIR=out python3 main.py
```
