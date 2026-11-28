# Scope Freeze Check

A tiny checker for bug-bounty scope-freeze notes. It verifies that a Markdown note contains the minimum fields needed before testing starts: program, platform, in-scope assets, out-of-scope assets, rewards, rules, identity, and next test.

## Usage

```bash
python3 scope_freeze_check.py scope-freeze.md
```

Exit code 0 means the note looks complete. Exit code 1 lists missing fields.

## Why

Scope mistakes waste hunts. This tool is a small guardrail before the first test: freeze the official scope, identity, rewards, and rules in one note, then check that nothing essential is missing.

## Related

- ForkProof Kit: https://github.com/Waguri-7/forkproof-kit
- Pilot Risk Scan: https://github.com/Waguri-7/pilot-risk-scan
