# Recurring Tasks

Columns: `Rule` | `Task` | `Block`

Supported rules:
- `daily` — every day
- `weekly:mon` — specific weekday(s), comma-separated (`mon`, `tue`, `wed`, `thu`, `fri`, `sat`, `sun`)
- `monthly:5` — specific day of the month (`1`..`31`)
- `biweekly:2026-01-05` — every 14 days starting from anchor date `YYYY-MM-DD`

| Rule | Task | Block |
| --- | --- | --- |
| daily | Review today's priorities and client inbox | Support |
| weekly:mon | Update sales pipeline and follow up on stalled leads | Pipeline |
| weekly:fri | Run weekly review and log billable hours | Finance |
| monthly:5 | Reconcile ledger.csv and set aside tax reserve | Finance |
| biweekly:2026-01-05 | Verify off-site backup archive | Support |
