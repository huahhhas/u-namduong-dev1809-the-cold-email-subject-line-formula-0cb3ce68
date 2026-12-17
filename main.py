#!/usr/bin/env python3
"""Write the cold-email subject-line formula entry to /output/entry.txt."""
import os

ENTRY = (
    "Formula: [Name], [Company]'s [specific problem] costs ~[amount]/mo "
    "\u2014 [peer company] fixed it in [timeframe]\n"
    "Example: Maya, Northwind's 38% checkout drop-off costs ~$8.4k/mo "
    "\u2014 Fernwood fixed it in 14 days"
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
