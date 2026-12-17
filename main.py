#!/usr/bin/env python3
"""Print a cold-email subject-line formula that earns the open."""

import os
from pathlib import Path

FORMULA = (
    "Formula: [their name] + [one specific thing you noticed] + "
    "[a tiny question]. Example: 'Maya — your checkout lost me at "
    "step two. Want the 30-second fix?' Specific beats clever: "
    "it proves a human looked before asking for a minute."
)


def output_path() -> Path:
    override = os.environ.get("ENTRY_OUTPUT") or os.environ.get("OUTPUT_DIR")
    if override:
        path = Path(override)
        return path if path.suffix else path / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(FORMULA + "\n", encoding="utf-8")
    assert len(FORMULA) <= 280 and len(FORMULA.split()) < 40
    print(f"wrote {len(FORMULA)} chars, {len(FORMULA.split())} words to {target}")


if __name__ == "__main__":
    main()
