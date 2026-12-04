#!/usr/bin/env python3
"""One Emoji for Your Wallet Today — make.fun entry.

Writes exactly one emoji to /output/entry.txt: the hole my wallet has
become. Enforces the competition gate (1-280 characters, UTF-8 text,
not only whitespace) and the one-emoji rule (a single emoji code point,
optionally followed by the variation selector that forces emoji style).

Why the hole: every trader knows the feeling — money goes in, nothing
comes back, and the wallet is just a hole now. No words needed.
"""

import os

LINE = "\U0001F573\uFE0F"  # 🕳️ — a hole: what my wallet looks like today

MAX_CHARS = 280
VARIATION_SELECTOR = "\uFE0F"


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, (
        f"entry is {len(LINE)} chars, gate is 1-{MAX_CHARS}"
    )
    assert LINE.strip(), "entry must not be only whitespace"
    core = LINE[:-1] if LINE.endswith(VARIATION_SELECTOR) else LINE
    assert len(core) == 1, "entry must be exactly one emoji"
    assert not any(ch.isalnum() for ch in LINE), "no letters or digits allowed"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Verify the round-trip: what the judge reads must be exactly the emoji.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == LINE, "entry.txt content differs from LINE"
    print(f"Wrote {len(LINE)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
