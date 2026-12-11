#!/usr/bin/env python3
"""Generate today's recurring tasks in notes/tasks.md without duplicates.

Zero external dependencies (Python 3.9+ stdlib only).
Reads a Markdown table from recurring/tasks.md with columns:
| Rule | Task | Block |
"""

from __future__ import annotations

import argparse
import datetime as dt
import pathlib
import sys
from typing import List, Tuple

WEEKDAYS = {
    "mon": 0,
    "tue": 1,
    "wed": 2,
    "thu": 3,
    "fri": 4,
    "sat": 5,
    "sun": 6,
}


def parse_tasks_table(markdown_text: str) -> List[Tuple[str, str, str]]:
    """Parse (rule, task, block) rows from a Markdown pipe table."""
    rows: List[Tuple[str, str, str]] = []
    for raw_line in markdown_text.splitlines():
        line = raw_line.strip()
        if not line.startswith("|") or not line.endswith("|"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) < 3:
            continue
        rule, task, block = cells[0], cells[1], cells[2]
        if rule.lower() == "rule" or set(rule) <= {"-", ":"}:
            continue
        if rule and task:
            rows.append((rule, task, block))
    return rows


def matches_rule(rule: str, today: dt.date) -> bool:
    """Return True if the schedule rule fires on `today`.

    Supported rules:
      - daily
      - weekly:mon (mon..sun, comma-separated like weekly:mon,thu)
      - monthly:5  (day of month 1..31)
      - biweekly:2026-01-05 (every 14 days from anchor YYYY-MM-DD, inclusive)
    """
    normalized = rule.strip().lower()
    if normalized == "daily":
        return True

    if normalized.startswith("weekly:"):
        days_part = normalized.split(":", 1)[1]
        targets = []
        for token in days_part.split(","):
            key = token.strip()[:3]
            if key not in WEEKDAYS:
                raise ValueError(f"Unknown weekday in rule: {rule}")
            targets.append(WEEKDAYS[key])
        return today.weekday() in targets

    if normalized.startswith("monthly:"):
        day_str = normalized.split(":", 1)[1].strip()
        day_num = int(day_str)
        if not 1 <= day_num <= 31:
            raise ValueError(f"Invalid monthly day in rule: {rule}")
        return today.day == day_num

    if normalized.startswith("biweekly:"):
        anchor_str = normalized.split(":", 1)[1].strip()
        anchor = dt.date.fromisoformat(anchor_str)
        delta = (today - anchor).days
        return delta >= 0 and delta % 14 == 0

    raise ValueError(f"Unsupported schedule rule: {rule}")


def sync_recurring_tasks(
    root: pathlib.Path,
    today: dt.date | None = None,
) -> List[str]:
    """Append due recurring tasks for `today` into notes/tasks.md idempotently.

    Returns the list of newly added task lines.
    """
    target_date = today or dt.date.today()
    date_iso = target_date.isoformat()

    recurring_file = root / "recurring" / "tasks.md"
    tasks_file = root / "notes" / "tasks.md"

    rows = parse_tasks_table(recurring_file.read_text(encoding="utf-8"))
    due = [(task, block) for rule, task, block in rows if matches_rule(rule, target_date)]

    tasks_file.parent.mkdir(parents=True, exist_ok=True)
    existing_text = tasks_file.read_text(encoding="utf-8") if tasks_file.exists() else "# Tasks\n"

    added: List[str] = []
    for task, block in due:
        tag = f"[recurring:{date_iso}]"
        entry = f"- [ ] {task} ({block}) {tag}" if block else f"- [ ] {task} {tag}"
        # Idempotent check: skip if task with this date tag already exists (open or checked)
        if f"{task} ({block}) {tag}" in existing_text or f"{task} {tag}" in existing_text:
            continue
        added.append(entry)

    if added:
        section_header = f"\n## {date_iso}\n"
        if f"## {date_iso}" not in existing_text:
            if not existing_text.endswith("\n"):
                existing_text += "\n"
            existing_text += section_header
        if not existing_text.endswith("\n"):
            existing_text += "\n"
        existing_text += "\n".join(added) + "\n"
        tasks_file.write_text(existing_text, encoding="utf-8")

    return added


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Add due recurring tasks to notes/tasks.md.")
    parser.add_argument("--date", help="Override date (YYYY-MM-DD). Defaults to today.")
    parser.add_argument("--root", default=".", help="Workspace root directory (default: .)")
    args = parser.parse_args(argv)

    today = dt.date.fromisoformat(args.date) if args.date else dt.date.today()
    added = sync_recurring_tasks(pathlib.Path(args.root), today=today)
    if added:
        print(f"Added {len(added)} task(s) for {today.isoformat()}:")
        for line in added:
            print(f"  {line}")
    else:
        print(f"No new recurring tasks for {today.isoformat()}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
