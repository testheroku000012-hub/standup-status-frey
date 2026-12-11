"""Standup Status: The AI Agent One-Liner entry.

Writes the exact one-line standup update to /output/entry.txt.
Deterministic, standard library only.
"""

import os

ENTRY = (
    "Shipped idempotent payments: each customer charged exactly once, "
    "14 times. Today: refunding 13 charges. "
    "Blocked: refunds are idempotent too."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    assert len(ENTRY) == 140, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
