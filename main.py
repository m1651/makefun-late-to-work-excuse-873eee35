#!/usr/bin/env python3
"""Write a one-line excuse for being late to work to /output/entry.txt."""

import os

# Revised for a tighter escalation: ready early -> spare time spent ->
# borrowed minutes, with the punchline ("terrible interest") landing last.
EXCUSE = (
    "Sorry I'm late \u2014 I was ready early, spent my spare time, "
    "then borrowed twenty minutes at terrible interest."
)

assert 1 <= len(EXCUSE) <= 140
assert "\n" not in EXCUSE and EXCUSE.strip()


def main() -> None:
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError:
        output_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
