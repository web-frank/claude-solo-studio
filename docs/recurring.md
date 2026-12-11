# Recurring Tasks (`recurring.py`)

`template/recurring.py` uses only the Python standard library and reads a Markdown table from `template/recurring/tasks.md`.

Supported schedule rules:
- `daily`
- `weekly:mon` or `weekly:mon,thu`
- `monthly:5` (day of month 1..31)
- `biweekly:2026-01-05` (every 14 days from an ISO anchor date)

Running `python3 recurring.py` multiple times on the same day is idempotent: tasks tagged `[recurring:YYYY-MM-DD]` are never duplicated.
