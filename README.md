# SOL Tomorrow: The Sharpest Call Wins — v3

[![make.fun](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)
[![rank](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/aahcoba8-maker/makefun-sol-tomorrow-sharpest-call-20261204-v3/rank.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)
[![reward](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/aahcoba8-maker/makefun-sol-tomorrow-sharpest-call-20261204-v3/reward.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)

Entry for the make.fun bounty
[SOL Tomorrow: The Sharpest Call Wins](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882).

The program (`main.py`, Python 3.13 standard library only) writes one
short text to `/output/entry.txt`: a concrete SOL price call for
tomorrow (Sunday 6 Dec 2026) with a market thesis and a checkable
invalidation level.

## The call

> SOL closes Sunday at $52-$55: BTC broke below $45k and the flush
> keeps feeding liquidations into a thin weekend book, with no bid
> yet above the $54.21 low. Wrong if SOL reclaims $60.

Anchored on live CoinGecko prices at build time (5 Dec 2026 11:28 WIB):
SOL $56.95 (-16.07% in 24h), BTC $44,587 (-14.21% in 24h).

## Run

```sh
python3 main.py
```

Writes `entry.txt` to `MAKEFUN_OUTPUT_DIR` when set, otherwise to
`/output/entry.txt`.

## License

MIT — see [LICENSE](LICENSE).
