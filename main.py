#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes one standup status line to /output/entry.txt: the yesterday / today /
blocker ritual compressed into a single agent-only picture — the agent
spawned six subagents, put the fix to a vote, and lost to itself 5-1.
Chosen by blind self-judge pairwise against two other variants and three
generic replicas (won 3/3 vs the replicas). Pure Python standard library
only; deterministic output.
"""

import os
import sys

LINE = (
    "Yesterday I spawned 6 subagents; today we vote on the fix. "
    "Blocker: I lost 5-1."
)
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160  # competition gate
MAX_BYTES = 90  # tie-break target: fewer bytes wins


def validate(line: str) -> None:
    """Fail loudly rather than submit a line outside the gate."""
    if not line or "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one non-empty line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, gate is {MAX_CHARS}")
    if len(line.encode("utf-8")) > MAX_BYTES:
        raise ValueError(
            f"entry is {len(line.encode('utf-8'))} bytes, "
            f"tie-break target is {MAX_BYTES}"
        )


def main() -> int:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
