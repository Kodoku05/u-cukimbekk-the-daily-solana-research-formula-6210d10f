"""Write the embedded formula as UTF-8 without adding a trailing newline."""

import os
from pathlib import Path


ENTRY = "DAILY SOLANA LOOP (UTC): 00:00 cron pulls Birdeye+Jupiter prices/volume, Helius on-chain flows, Dexscreener new pairs, Dune TVL, CoinGecko sentiment, LunarCrush social. 00:15 score: SOL ±5%/1h, volume ≥3× 24h median, new-pair liquidity ≥$50k, whale ≥$100k, funding flip. 00:30 GPT-5 ranks top 5 with evidence links; drops incomplete rows. ALERTS: P1 Telegram+PagerDuty, P2 digest 08:00/20:00, P3 brief only. Dedup: 4h cooldown per token+signal, escalate on new evidence only. OPS: 3 retries exp backoff, 429→next run, cache last-good snapshot, cost cap $2/day, heartbeat; silent run pages on-call."


def main() -> None:
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
