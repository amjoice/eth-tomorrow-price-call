#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins - a make.fun entry.

Writes the sharpest one-to-two-sentence call on ETH for the next trading
day (Thursday 10 December 2026) to /output/entry.txt. Pure stdlib,
deterministic, no network, no secrets.

The call (159 characters, 2 sentences):
    ETH falls tomorrow: November CPI prints above 3.7% year-on-year at
    08:30 ET, extending the ETF-outflow selloff toward $1,370. Wrong if
    ETH trades above $1,512.

Why this call, grounded in the tape as of 9 December 2026 (~08:30 WIB):
- ETH trades ~$1,427, down from ~$1,645 a week earlier, after a weekend
  crash to ~$1,247-1,300 (lowest since January 2023) and a ~15% bounce.
  Price sits below its 20/50/100-day EMAs ($1,617-2,045) with RSI near
  28: oversold, but the trend is still bearish.
- The catalyst is tomorrow's scheduled event: US November CPI, released
  Thursday 10 December at 08:30 ET, consensus 3.7% year-on-year headline
  (2.9% core). A print above 3.7% is one checkable number that extends
  the selloff; the Fed's 25bp hike lands today (9 Dec) and is ~93% priced,
  so CPI is the live trigger for tomorrow.
- US spot ETH ETFs have shed $957 million across 14 straight outflow
  sessions since 16 November: the selloff has a real flow behind it.
- Invalidation is one exact price: $1,512, the published resistance level
  (ETH touched $1,500 on Monday and was turned back). Reclaiming $1,512
  genuinely proves the bearish call wrong. The $1,370 target is the
  immediate support level below spot.
"""
import os

# Named parts of the call, joined by build_call() into the final string.
# Keeping the pieces separate makes the direction, catalyst, flow and
# invalidation each independently checkable against the tape.
DIRECTION = "ETH falls tomorrow"
CATALYST = "November CPI prints above 3.7% year-on-year at 08:30 ET"
FLOW = "extending the ETF-outflow selloff toward $1,370"
INVALIDATION = "Wrong if ETH trades above $1,512"

EXPECTED_LENGTH = 159


def build_call():
    """Assemble the price call from its named parts.

    Sentence one states the direction, the CPI catalyst and the flow
    behind the move; sentence two states the single invalidation price.
    Returns exactly 159 characters.
    """
    first_sentence = "{direction}: {catalyst}, {flow}.".format(
        direction=DIRECTION,
        catalyst=CATALYST,
        flow=FLOW,
    )
    call = "{first} {invalidation}.".format(
        first=first_sentence,
        invalidation=INVALIDATION,
    )
    if len(call) != EXPECTED_LENGTH:
        raise ValueError(
            "call length changed: expected %d, got %d"
            % (EXPECTED_LENGTH, len(call))
        )
    return call


def main():
    call = build_call()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(call)


if __name__ == "__main__":
    main()
