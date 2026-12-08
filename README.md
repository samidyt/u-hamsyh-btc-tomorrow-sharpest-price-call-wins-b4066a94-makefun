[![BTC Tomorrow: Sharpest Price Call Wins](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/c/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![Rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/samidyt/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94-makefun/rank.svg)](https://make.fun/c/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![Reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/samidyt/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94-makefun/reward.svg)](https://make.fun/c/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

# BTC Tomorrow: Sharpest Price Call Wins

Entry for [BTC Tomorrow: Sharpest Price Call Wins](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94) on make.fun.

## What it does

`main.py` writes tomorrow's BTC call to `/output/entry.txt`: one coherent
two-sentence thesis naming the expected price move, the single key
catalyst, and an exact invalidation level.

The call for Wednesday 9 December 2026:

> Tomorrow BTC grinds higher toward $48,800 as dip-buyers keep defending
> the $46,000 zone and pre-Fed positioning flows lift it into Wednesday's
> Fed decision. The call is dead on an hourly close below $46,000.

- **Direction:** higher, toward $48,800 resistance.
- **Catalyst:** pre-Fed positioning flows plus dip-buying defending $46,000
  ahead of the Fed decision on Wed 9 Dec 2:00 PM ET.
- **Invalidation:** an hourly close below $46,000 — the base of the
  rebound from the $40,864 low of 5–6 Dec (Monday's low zone
  $45,850–$46,067). Losing it means the dip-buying thesis is wrong.

## Run

```sh
python3 main.py
```

The program is deterministic: it writes the same text on every run
(verified byte-identical across two runs). It reads no network, no files
outside the repository, and no environment secrets. `MAKEFUN_OUTPUT_DIR`
overrides the output directory (default `/output`).

## License

MIT — see [LICENSE](LICENSE).
