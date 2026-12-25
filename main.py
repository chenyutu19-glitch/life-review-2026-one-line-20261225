"""Funniest One-Line Review of Your Own Life in 2026.

Writes the single entry line to /output/entry.txt (gate: 1-200 chars).
Final line: critic's voice, broken resolution, sequel punchline.
"""

import os

LINE = (
    "2026 was a film where the hero said 'next week I'll get my life "
    "together' for twelve straight months, and somehow got a sequel."
)


def main() -> None:
    line = " ".join(LINE.split())
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 200, len(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
