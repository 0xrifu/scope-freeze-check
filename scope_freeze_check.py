#!/usr/bin/env python3
"""Check that a bug-bounty scope-freeze note has the minimum filing fields."""

import sys
from pathlib import Path

REQUIRED = [
    "Program",
    "Platform",
    "In scope",
    "Out of scope",
    "Rewards",
    "Rules",
    "Identity",
    "Next test",
    "Known issues",
    "Payout gates",
    "Fee or deposit",
    "KYC documents",
    "Payout asset",
    "Payout chain",
]


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: scope_freeze_check.py <scope-freeze.md>")
        return 2

    text = Path(sys.argv[1]).read_text(encoding="utf-8")
    missing = [field for field in REQUIRED if field.lower() not in text.lower()]
    if missing:
        print("Missing fields: " + ", ".join(missing))
        return 1

    print("Scope freeze looks complete.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
