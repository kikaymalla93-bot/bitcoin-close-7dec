#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December — make.fun entry.

Writes one exact BTC/USDT daily-close call for 7 December 2026 plus one
sentence of concrete reasoning to /output/entry.txt.

Stdlib only, no network: the call is fixed at build time from the market
read on 6 December 2026 (BTC ~$43,170 on Binance, after the 5 December
flush from ~$52,500 to a $43,060 low and a record $4B capitulation day).
"""

from pathlib import Path

# One exact price in USD for the Binance BTC/USDT daily close on 7 Dec 2026,
# plus one sentence of reasoning naming the level and the flow behind it.
ENTRY = (
    "$42,619. After the record 4-billion-dollar capitulation flush on "
    "5 December, buyers held the $42,000 low set on 4 December while the "
    "bounce stalls below the $45,884 resistance, so the close settles just "
    "above the defended shelf."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 240:
        raise ValueError(f"entry is {len(text)} chars, must be 1-240")
    # Exactly one call price up front, then exactly one sentence of reasoning.
    if not text.startswith("$42,619. "):
        raise ValueError("entry must open with the single call price")
    if text.count(".") != 2:
        raise ValueError("entry must hold exactly one sentence of reasoning")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
