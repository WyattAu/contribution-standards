#!/usr/bin/env python3
"""check-canon: CONTRIBUTION-CORE REQ resolution + ledger schema gate (AGENTS.md rule 4).

Fails when:
  - a REQ-Cn anchor referenced in any Markdown does not exist in CONTRIBUTION-CORE.md
  - a ledger row is missing a required column
  - a Tier-1 repo row lacks an operator oversight mark (REQ-C2 oracle)
  - a ledger status is outside the closure set (REQ-C8 oracle)
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CORE = ROOT / "CONTRIBUTION-CORE.md"
LEDGER = ROOT / "docs" / "UPSTREAM-LEDGER.md"

TIER1_MARKERS = ("quinn", "biome", "oven-sh", "bun", "rust-lang", "tokio")
OVERSIGHT_OK = ("operator-approved", "reviewed")
STATUS_OK = {"merged", "diagnosis-accepted", "closed-with-lesson", "withdrawn", "open"}


def req_ids_in_core() -> set[str]:
    ids = set(re.findall(r"REQ-C(\d+)", CORE.read_text()))
    return {f"REQ-C{i}" for i in ids}


def req_ids_referenced() -> set[str]:
    refs: set[str] = set()
    for md in ROOT.rglob("*.md"):
        refs |= set(re.findall(r"REQ-C\d+", md.read_text()))
    return refs


def check_ledger(errors: list[str]) -> None:
    if not LEDGER.exists():
        errors.append("docs/UPSTREAM-LEDGER.md missing")
        return
    lines = [
        line
        for line in LEDGER.read_text().splitlines()
        if line.startswith("|") and not set(line) <= {"|", "-", " ", ":"}
    ]
    if len(lines) < 2:
        errors.append("ledger has no header + at least one row")
        return
    header = [c.strip().lower() for c in lines[0].strip("|").split("|")]
    for line in lines[1:]:
        cols = [c.strip() for c in line.strip("|").split("|")]
        row = dict(zip(header, cols))
        repo = row.get("repo", "?")
        for col in ("repo", "rung", "artifact", "oversight", "status", "evidence"):
            if col not in row:
                errors.append(f"{repo}: ledger header missing column '{col}'")
        if not all(cols):
            errors.append(f"{repo}: empty ledger cell")
        if any(m in repo.lower() for m in TIER1_MARKERS):
            ov = row.get("oversight", "").lower()
            status = row.get("status", "").lower()
            approved = any(m in ov for m in OVERSIGHT_OK)
            # A recorded historical violation is compliant *recording*:
            # explicit `violation:` marker, allowed only on closed-with-lesson rows.
            recorded = ov.startswith("violation:") and status == "closed-with-lesson"
            if not (approved or recorded):
                errors.append(f"{repo}: Tier-1 row without operator oversight mark (REQ-C2)")
        status = row.get("status", "").lower()
        if status and status not in STATUS_OK:
            errors.append(f"{repo}: status '{status}' not in closure set (REQ-C8)")


def main() -> int:
    errors: list[str] = []
    missing = req_ids_referenced() - req_ids_in_core()
    for ref in sorted(missing):
        errors.append(f"{ref} referenced but not defined in CONTRIBUTION-CORE.md")
    check_ledger(errors)
    if errors:
        print("check-canon: FAIL")
        for e in errors:
            print(f"  - {e}")
        return 1
    print(f"check-canon: OK ({len(req_ids_in_core())} REQs, ledger valid)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
