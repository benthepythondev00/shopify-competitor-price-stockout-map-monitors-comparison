#!/usr/bin/env python3
"""Anti-slop, disclosure, and factual consistency linter for the roundup repo."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
DATA = ROOT / "data" / "shopify_stockout_map_monitors_2026.json"
VERIFICATION_LOG = ROOT / "docs" / "verification-log.md"

BANNED_CHARS = {
    "\u2014": "em dash",
    "\u2013": "en dash",
    "\u200b": "zero-width space",
    "\ufeff": "BOM",
}

BANNED_PHRASES = [
    r"\bdelve\b",
    r"\bseamless(?:ly)?\b",
    r"\bleverage\b",
    r"\bgame[- ]changer\b",
    r"\bunlock(?:s|ing)?\b",
    r"\belevate\b",
    r"\bcutting[- ]edge\b",
    r"\brevolutioniz(?:e|ing)\b",
    r"\bsynergy\b",
    r"\bin today'?s fast-paced\b",
    r"\bit'?s worth noting\b",
]


def lint_text(path: Path, text: str) -> list[str]:
    errors: list[str] = []
    for ch, label in BANNED_CHARS.items():
        if ch in text:
            errors.append(f"{path.name}: contains forbidden {label}")
    for pattern in BANNED_PHRASES:
        m = re.search(pattern, text, re.I)
        if m:
            errors.append(f"{path.name}: contains banned AI-slop phrase '{m.group(0)}'")
    return errors


def main() -> int:
    errors: list[str] = []
    for p in (README, VERIFICATION_LOG):
        if not p.is_file():
            errors.append(f"missing required file: {p.name}")
            continue
        text = p.read_text(encoding="utf-8")
        errors.extend(lint_text(p, text))

    readme_text = README.read_text(encoding="utf-8")
    first_block = "\n".join(readme_text.splitlines()[:12])
    if "Disclosure: I built and run PriceSentry by Listingrail" not in first_block:
        errors.append("README.md: explicit upfront disclosure must appear within the first 12 lines")
    if "2026-12-25" not in readme_text:
        errors.append("README.md: missing verification date 2026-12-25")

    data = json.loads(DATA.read_text(encoding="utf-8"))
    if not data.get("disclosure", "").startswith("Disclosure: I built and run PriceSentry by Listingrail"):
        errors.append("data JSON: missing or malformed upfront disclosure")
    if data.get("verified_date") != "2026-12-25":
        errors.append("data JSON: unexpected verified_date")

    if errors:
        for e in errors:
            print(f"FAIL: {e}", file=sys.stderr)
        return 1
    print("OK: content lint passed (disclosure present, zero em/en dashes, zero AI-slop phrases)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
