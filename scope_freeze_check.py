#!/usr/bin/env python3
"""Check that a bug-bounty scope-freeze note has complete filing fields."""

import re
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

INVALID_VALUES = {"", "tbd", "unknown", "todo", "n/a", "na", "-"}
PLACEHOLDER_WORDS = {"tbd", "unknown", "todo", "pending", "later"}


def field_value(text: str, field: str) -> str | None:
    pattern = re.compile(rf"^\s*(?:[-*]\s*)?{re.escape(field)}\s*:\s*(.*)$", re.IGNORECASE | re.MULTILINE)
    match = pattern.search(text)
    if not match:
        return None
    return match.group(1).strip()


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: scope_freeze_check.py <scope-freeze.md>")
        return 2

    path = Path(sys.argv[1])
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as exc:
        print(f"Cannot read {path}: {exc.strerror or exc}")
        return 2

    missing = []
    invalid = []
    for field in REQUIRED:
        value = field_value(text, field)
        if value is None:
            missing.append(field)
        elif value.lower() in INVALID_VALUES or PLACEHOLDER_WORDS.intersection(re.findall(r"[a-z]+", value.lower())):
            invalid.append(field)

    if missing:
        print("Missing fields: " + ", ".join(missing))
    if invalid:
        print("Incomplete fields: " + ", ".join(invalid))
    if missing or invalid:
        return 1

    print("Scope freeze looks complete.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
