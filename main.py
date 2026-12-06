#!/usr/bin/env python3
"""Call the Bitcoin number — make.fun entry.

One definite price call plus one reasoning sentence, written to
$MAKEFUN_OUTPUT_DIR/entry.txt and printed identically to stdout.
Standard library only.
"""

import os

ENTRY = (
    "Bitcoin: $42,500 at 20:45 SG on 6 December 2026. "
    "US spot Bitcoin ETFs bled $715.6 million on 3 December after 10 straight "
    "outflow sessions totalling $4.18 billion, and with the Fed expected to hike "
    "25bp on 9 December, institutional bids stay absent, so the $42,000 Friday "
    "low gets retested and price settles just above it."
)


def main():
    text = ENTRY.strip()
    # Output gate: exactly one trailing period, no double spaces anywhere.
    assert text.endswith(".") and not text.endswith(".."), "bad trailing period"
    assert "  " not in text, "double space in entry"
    assert text.count(".") >= 2, "entry must carry number + one reasoning sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
