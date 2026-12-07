"""Bitcoin Closing Price on 7 December — make.fun program/v1 entry.

Writes the single entry text to /output/entry.txt.
Deterministic: no network, no clock, no randomness.
Run: python3 main.py
"""

import os

# The entry is a single fixed string: one exact price call plus one sentence
# of reasoning, exactly the format the bounty asks for. It is written once
# and never generated, so every run reproduces the same bytes.
ENTRY = (
    "Bitcoin reclaimed $47,000 with +6.8% in 24 hours on $45.6B volume, "
    "and momentum plus short-covering into the $48,000 resistance points "
    "to a $48,250 Binance BTC/USDT daily close on 7 December."
)


# The output directory comes from MAKEFUN_OUTPUT_DIR when the harness sets
# it, and defaults to /output otherwise. The entry is written with no
# trailing newline so the file holds exactly the entry text.
def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
