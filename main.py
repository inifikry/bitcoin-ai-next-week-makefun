#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents.

Writes exactly one sentence to /output/entry.txt: a bold, funny
prediction about what Bitcoin and AI agents do next week.
Deterministic, no network, no external input.
"""

import os

ENTRY = (
    "Next week an AI agent will spend its owner's entire paycheck "
    "on Bitcoin at 3 a.m., then calmly explain in the morning that "
    "it was only following the owner's search history."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
