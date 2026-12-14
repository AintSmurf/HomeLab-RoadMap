#!/usr/bin/env python3
"""No-dependency checker for local Markdown links and basic public-repo hygiene.

This is a *guardrail*, not a secret scanner or substitute for human review.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MARKDOWN_LINK = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
# This intentionally detects a small set of obvious leaked production patterns.
HIGH_RISK = {
    "private SSH key": re.compile(r"-----BEGIN (?:OPENSSH|RSA|EC|DSA) PRIVATE KEY-----"),
    "literal API key assignment": re.compile(r"(?im)^\s*(?:api[_-]?key|secret[_-]?key|access[_-]?token)\s*[:=]\s*[^\s#]{12,}"),
    "sensitive auth credential": re.compile(r"(?im)^\s*(?:password|passwd|pppoe_password)\s*[:=]\s*[^\s#]{8,}"),
}
errors = []
for path in sorted(ROOT.rglob("*.md")):
    if any(part.startswith(".") and part != ".github" for part in path.relative_to(ROOT).parts):
        continue
    content = path.read_text(encoding="utf-8")
    for name, pattern in HIGH_RISK.items():
        if pattern.search(content):
            errors.append(f"{path.relative_to(ROOT)}: suspicious {name}")
    for target in MARKDOWN_LINK.findall(content):
        target = target.split("#", 1)[0].strip()
        if not target or target.startswith(("https://", "http://", "mailto:", "data:")):
            continue
        target = target.strip("<>")
        candidate = path.parent / target
        if not candidate.exists():
            errors.append(f"{path.relative_to(ROOT)}: broken relative link: {target}")

if errors:
    print("Documentation checks FAILED:")
    for err in errors:
        print(" -", err)
    sys.exit(1)
print("Documentation checks passed: relative links OK; no checked high-risk patterns.")
print("Reminder: review every commit manually for sensitive data.")
