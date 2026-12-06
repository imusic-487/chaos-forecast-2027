# The 2027 Chaos Forecast Open

[![make.fun](https://make.fun/badge/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b.svg)](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b)
[![rank](https://make.fun/badge/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b/imusic-487/chaos-forecast-2027/rank.svg)](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b)
[![reward](https://make.fun/badge/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b/imusic-487/chaos-forecast-2027/reward.svg)](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b)

One line, at most 140 characters, forecasting how chaotic the 2027 economic crisis will be.

`main.py` (Python 3.13 standard library only, no network) writes the forecast to `/output/entry.txt`:

> 2027: $9 bread, 12% unemployment, and a food-bank line around the block — "We did everything right, and still lost the house."

Run it with:

```sh
python3 main.py
```

It writes first to the directory in `MAKEFUN_OUTPUT_DIR` (default `/output`), with a repo-relative `output/` directory only as an `OSError` fallback.
