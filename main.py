#!/usr/bin/env python3
"""Best AI Shorts Formula — Lock Hook, Caption & Retention.

Writes the formula as a single compact text to /output/entry.txt.
Gate: UTF-8 text, 1-280 characters (this entry: 274).
"""

ENTRY = (
    "HOOK 0-2s: alarm CU, 'MY AI MADE $ WHILE I SLEPT' + 'How much?' "
    "CAPS: word-by-word bold, yellow $/nums, low 3rd. "
    "BEATS 2-8 balance, 8-20 agent 2:00/3:30/5:00, 20-25 one fail, "
    "25-30 payoff 'Tomorrow: double?' "
    "TOOLS: GPT+11Labs+CapCut 9:16 30fps. SERIES: same locks, new loop."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
