#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction.

Writes a single-line doomsday prediction to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback: local out/entry.txt). Deterministic, stdlib only, no network.
"""

import os
from pathlib import Path

ENTRY = (
    "The world ends on Tuesday, February 29, 2028, when the leap day hands "
    "the universe an invoice for 2,000 years of unpaid overtime and the "
    "universe declares bankruptcy instead of paying."
)


def main() -> int:
    # Self-check: the gate requires one non-blank line of 1-200 characters.
    lines = ENTRY.splitlines()
    if len(lines) != 1 or not ENTRY.strip() or not 1 <= len(ENTRY) <= 200:
        raise SystemExit(
            "entry fails the 1-200 character single-line gate: "
            f"{len(ENTRY)} chars, {len(lines)} line(s)"
        )
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    output_path = Path(output_dir) / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
