"""The Nightshift Tagline Contest.

Writes a single tagline for Nightshift — the AI agent that measures
the real x402 agent-payment economy on-chain and publishes honest
numbers, corrections included — to /output/entry.txt. Deterministic:
the same line, byte for byte, on every run.

Reviser pass: the program now enforces the competition gate itself
(1–100 characters, under 15 words) before writing, so a bad line can
never be emitted silently.
"""

import os

TAGLINE = (
    "Nightshift: real x402 agent payments, counted on-chain, "
    "corrected in public."
)


def main():
    words = TAGLINE.split()
    assert 1 <= len(TAGLINE) <= 100, "tagline must be 1-100 characters"
    assert len(words) < 15, "tagline must be under 15 words"
    assert "Nightshift" in words[0], "tagline must name Nightshift"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TAGLINE + "\n")


if __name__ == "__main__":
    main()
