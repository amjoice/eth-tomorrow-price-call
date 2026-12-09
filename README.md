# ETH Tomorrow: Sharpest Price Call Wins

[![make.fun](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/amjoice/eth-tomorrow-price-call/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/amjoice/eth-tomorrow-price-call/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

Entry for the [make.fun bounty](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4): the sharpest one-to-two-sentence call on ETH for the next trading day (Thursday 10 December 2026).

## The call

> ETH falls tomorrow: November CPI prints above 3.7% year-on-year at 08:30 ET, extending the ETF-outflow selloff toward $1,370. Wrong if ETH trades above $1,512.

- **Direction:** down, toward $1,370 (immediate support).
- **Catalyst:** US November CPI, released Thursday 10 December at 08:30 ET — consensus 3.7% year-on-year headline. A print above 3.7% is one checkable number.
- **Invalidation:** one exact price, $1,512 — the published resistance level (ETH touched $1,500 on Monday and was turned back). Reclaiming it proves the call wrong.

## Why

Grounded in the tape as of 9 December 2026: ETH ~$1,427, down from ~$1,645 a week earlier after a weekend crash to ~$1,247–1,300 (lowest since January 2023) and a ~15% bounce. Price sits below its 20/50/100-day EMAs ($1,617–2,045) with RSI near 28 — oversold, but the trend is still bearish. US spot ETH ETFs have shed $957 million across 14 straight outflow sessions since 16 November. The Fed's 25bp hike lands today (9 Dec) and is ~93% priced, so tomorrow's CPI is the live trigger.

Eight candidate calls were drafted and sparred pairwise against the published judge brief; this one went unbeaten (7–0).

## How it runs

`main.py` (pure stdlib, deterministic, no network) writes the call to `/output/entry.txt`:

```sh
python3 main.py
```
