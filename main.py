"""ETH Tomorrow: Sharpest Price Call Wins -- Akun 2 (@wantorieta15).

Writes one short ETH forecast for tomorrow (10 Dec 2026) to entry.txt.
Price anchor: ETH $1,434.04 at revision time (9 Dec 2026 ~06:55 WITA),
24h range $1,407.66-$1,463.90, -1.7% in 24h, -13.7% in 7 days,
7d low $1,280.62 (CoinGecko public API). Stdlib only; no network
calls at run time.
"""

import os

ENTRY = (
    "ETH closes tomorrow at $1,398. The bounce off the $1,281 weekly low "
    "is dead: ETH is down 13.7% in seven days, rejected twice at "
    "$1,460-$1,465, and the $1,408 24-hour low is about to break. "
    "Leveraged longs keep cutting risk, spot ETF flows are stalled, and "
    "no dip buyers are defending the tape. Once $1,400 gives way, "
    "stop-losses cascade into the close. "
    "Wrong if ETH posts a daily close above $1,472."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
