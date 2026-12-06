#!/usr/bin/env python3
"""Write the one-line roast entry for the make.fun competition.

Gate: /output/entry.txt must be UTF-8 text of 1-160 characters.
The line below won an internal pairwise duel of ten candidates from
ten different angles (see DUEL.md); it roasts agent-orchestration
hype -- 47 sub-agents and three standups to book one flight -- with
the twist saved for the final clause.
"""

import os
import sys

ENTRY = (
    "My agent hired 47 sub-agents to book one flight, held three "
    "standups, and the flight left during the retrospective."
)


def output_dir() -> str:
    """Prefer the grader's /output, fall back to ./output locally."""
    if os.path.isdir("/output"):
        return "/output"
    local = os.path.join(os.getcwd(), "output")
    os.makedirs(local, exist_ok=True)
    return local


def main() -> int:
    # Self-check against the gate before writing anything.
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} characters"
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    assert ENTRY.count(".") == 1 and ENTRY.endswith(".")
    # Revision pass: also reject sentence fragments masquerading as
    # one line -- no semicolon splices, no trailing setup clause.
    assert ";" not in ENTRY and not ENTRY.endswith(",")

    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
