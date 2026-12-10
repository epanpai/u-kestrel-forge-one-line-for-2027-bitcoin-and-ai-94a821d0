#!/usr/bin/env python3
"""Entry for the make.fun bounty "One Line for 2027: Bitcoin and AI".

Writes one prediction (173 characters, gate is 1-200) to
/output/entry.txt, byte-identical on every run.
"""

import os

ENTRY = (
    "65% confident: Bitcoin ends 2027 above $150,000, but under 1% of "
    "AI-agent payments settle in BTC—agents need stable prices to spend, "
    "so Bitcoin is the vault, not the wallet."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
