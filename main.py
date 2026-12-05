#!/usr/bin/env python3
"""SOL Tomorrow v3 — sharpest SOL price call for Sunday 6 Dec 2026.

The call is frozen at build time from live CoinGecko prices checked
5 Dec 2026 11:28 WIB: SOL $56.95 (-16.07% in 24h), BTC $44,587
(-14.21% in 24h), SOL 24h range $54.21-$68.10.

Thesis: BTC broke below $45k and the flush is still feeding
liquidations into a thin weekend book, while SOL has shown no bid
yet above its $54.21 24h low, so the close drifts lower instead of
bouncing. The call is wrong if SOL reclaims $60.

The program writes exactly one text (1-300 characters, two
sentences) to entry.txt, in MAKEFUN_OUTPUT_DIR when set, else
/output/entry.txt. Standard library only, no network.
"""

import os
from pathlib import Path

CALL = (
    "SOL closes Sunday at $52-$55: BTC broke below $45k and the flush "
    "keeps feeding liquidations into a thin weekend book, with no bid "
    "yet above the $54.21 low. Wrong if SOL reclaims $60."
)


def main() -> None:
    text = CALL.strip()
    if not 1 <= len(text) <= 300:
        raise SystemExit(f"entry must be 1-300 characters, got {len(text)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    out_path = Path(out_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} characters to {out_path}")


if __name__ == "__main__":
    main()
