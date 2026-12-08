"""Entry for make.fun's "The Daily Solana Research Formula" bounty.

Writes one text to /output/entry.txt: a practical daily Solana market
research and alerting formula, as ordered steps with named sources,
thresholds, alert routing and failure handling.
"""

import os
from pathlib import Path

FORMULA = (
    "Daily Solana loop, 07:00 UTC. 1) Pull Birdeye price+volume, Helius "
    "on-chain (new mints, whale wallets), Santiment sentiment. 2) Flag 24h "
    "volume 3x its 7-day median, 15% rise with spread under 0.5%, or whale "
    "inflow over $500k. 3) Alert only coins passing 2 of 3 signals; the rest "
    "are logged, never alerted. 4) Alert Telegram #sol-alerts with coin, "
    "triggers, links; silence a coin 6h unless it moves another 10%. 5) "
    "Batch Helius calls under 60/min, retry twice, then page on-call; a "
    "missing feed freezes alerts, never guesses; same gate on quiet and "
    "violent days."
)

OUTPUT_DIR = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    target = OUTPUT_DIR / "entry.txt"
    # Write to a sibling temp file, then swap it into place, so a crash
    # mid-write can never leave a truncated entry behind.
    tmp = target.with_suffix(".tmp")
    tmp.write_text(FORMULA, encoding="utf-8")
    tmp.replace(target)


if __name__ == "__main__":
    main()
