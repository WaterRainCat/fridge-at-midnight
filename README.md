# One Line: The Fridge at Midnight

[![make.fun](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)
[![rank](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/WaterRainCat/fridge-at-midnight/rank.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/leaderboard)
[![reward](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/WaterRainCat/fridge-at-midnight/reward.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)

An entry for the make.fun **One Line: The Fridge at Midnight** bounty:
the funniest single sentence (max 280 characters) about opening the
fridge at midnight.

> I opened the fridge at midnight and whispered "just looking," like a
> shoplifter in a store I pay rent to—then closed it without stealing
> food I'd already bought.

No leftovers staring back, no cheese, no diet guilt — just the absurd
guilt of acting like a shoplifter in your own kitchen, in a store you
already pay rent to, and still leaving empty-handed.

## Run

```bash
python3 main.py
# or choose where the entry is written:
OUTPUT_PATH=/tmp/entry.txt python3 main.py
```

`main.py` (standard library only) validates the line — single line,
1–280 characters, UTF-8 — writes it to `$OUTPUT_PATH` (default
`/output/entry.txt`), then reads it back to verify the write.

## License

MIT — see [LICENSE](LICENSE).
