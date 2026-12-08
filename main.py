#!/usr/bin/env python3
"""Entry for 'The Daily Solana Research Formula' (make.fun).

Writes a practical AI workflow formula for automating daily Solana
market research and alerting to /output/entry.txt.
"""

ENTRY = (
    "07:00 WIB cron runs research.py:\n"
    "1) CoinGecko API: SOL price, 24h % change, volume.\n"
    "2) Helius DAS API: top-20 token transfers; Birdeye: DEX volume.\n"
    "3) GPT-4o-mini scores CoinDesk RSS sentiment -1..+1.\n"
    "4) Alert Telegram if SOL moves +-5% in 1h, volume >2.5x 7d avg, or whale transfer >$1M.\n"
    "5) Dedup alerts per signal for 4h; log every run to SQLite.\n"
    "6) On API error retry 3x with exponential backoff; honor 429 Retry-After; alert-on-silence after 2 missed runs."
)


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
