#!/usr/bin/env python3
"""Validate template/ integrity: file size limit, no secrets, and valid [[wikilinks]] in memory/."""

from __future__ import annotations

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "template"
MEMORY = TEMPLATE / "memory"

MAX_FILE_BYTES = 1024 * 1024  # 1 MB
SECRET_PATTERNS = [
    re.compile(r"sk-[A-Za-z0-9]{20,}"),
    re.compile(r"ghp_[A-Za-z0-9]{20,}"),
    re.compile(r"-----BEGIN [A-Z ]+PRIVATE KEY-----"),
    re.compile(r"/Users/[A-Za-z0-9._-]+"),
    re.compile(r"@gmail\.com", re.IGNORECASE),
]
WIKILINK_RE = re.compile(r"\[\[([^\]]+)\]\]")


def main() -> int:
    errors: list[str] = []

    if not TEMPLATE.is_dir():
        print("ERROR: template/ directory not found", file=sys.stderr)
        return 1

    # 1. File size and secret scan
    for path in sorted(TEMPLATE.rglob("*")):
        if not path.is_file():
            continue
        size = path.stat().st_size
        rel = path.relative_to(ROOT)
        if size > MAX_FILE_BYTES:
            errors.append(f"File exceeds 1 MB: {rel} ({size} bytes)")
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for pat in SECRET_PATTERNS:
            if pat.search(text):
                errors.append(f"Suspicious pattern {pat.pattern!r} in {rel}")

    # 2. Check [[wikilinks]] in template/memory/
    if not MEMORY.is_dir():
        errors.append("Missing template/memory/ directory")
    else:
        available_stems = {p.stem for p in MEMORY.glob("*.md")}
        for md in sorted(MEMORY.glob("*.md")):
            text = md.read_text(encoding="utf-8")
            for match in WIKILINK_RE.finditer(text):
                target = match.group(1).split("|")[0].strip()
                if target.endswith(".md"):
                    target = target[:-3]
                if target not in available_stems:
                    errors.append(f"Broken memory link [[{target}]] in {md.relative_to(ROOT)}")

    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1

    print("Template check passed: file sizes, secret scan, and memory links are valid.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
