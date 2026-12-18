#!/usr/bin/env python3
"""Entry: The Cold-Email Subject Line Formula.

Writes one reusable fill-in subject-line formula plus a filled example,
under 40 words total.
"""
import os

LINE = (
    "Formula: '[Your win] for [their role] at [company]?' "
    "Example: 'Cut signup drop 30% for a SaaS CTO at Vex?'."
)

OUTPUT_FILE = "entry.txt"


def compose_line():
    return LINE.strip()


def word_count():
    return len(compose_line().split())


def char_count():
    return len(compose_line())


def main():
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, OUTPUT_FILE), "w", encoding="utf-8") as handle:
        handle.write(compose_line())


if __name__ == "__main__":
    main()
