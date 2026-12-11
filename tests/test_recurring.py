from __future__ import annotations

import datetime as dt
import pathlib
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "template"))
import recurring  # noqa: E402


class RecurringTests(unittest.TestCase):
    def test_parse_tasks_table(self) -> None:
        md = """
# Title
| Rule | Task | Block |
| --- | --- | --- |
| daily | Inbox check | Support |
| weekly:mon | Pipeline review | Pipeline |
"""
        rows = recurring.parse_tasks_table(md)
        self.assertEqual(
            rows,
            [
                ("daily", "Inbox check", "Support"),
                ("weekly:mon", "Pipeline review", "Pipeline"),
            ],
        )

    def test_daily_rule(self) -> None:
        self.assertTrue(recurring.matches_rule("daily", dt.date(2026, 3, 4)))

    def test_weekly_rule(self) -> None:
        monday = dt.date(2026, 1, 5)
        tuesday = dt.date(2026, 1, 6)
        thursday = dt.date(2026, 1, 8)
        self.assertTrue(recurring.matches_rule("weekly:mon", monday))
        self.assertFalse(recurring.matches_rule("weekly:mon", tuesday))
        self.assertTrue(recurring.matches_rule("weekly:mon,thu", thursday))

    def test_monthly_rule(self) -> None:
        self.assertTrue(recurring.matches_rule("monthly:5", dt.date(2026, 2, 5)))
        self.assertFalse(recurring.matches_rule("monthly:5", dt.date(2026, 2, 6)))

    def test_biweekly_rule(self) -> None:
        self.assertTrue(recurring.matches_rule("biweekly:2026-01-05", dt.date(2026, 1, 5)))
        self.assertFalse(recurring.matches_rule("biweekly:2026-01-05", dt.date(2026, 1, 12)))
        self.assertTrue(recurring.matches_rule("biweekly:2026-01-05", dt.date(2026, 1, 19)))
        self.assertFalse(recurring.matches_rule("biweekly:2026-01-05", dt.date(2025, 12, 22)))

    def test_invalid_rules_raise(self) -> None:
        with self.assertRaises(ValueError):
            recurring.matches_rule("weekly:funday", dt.date(2026, 1, 5))
        with self.assertRaises(ValueError):
            recurring.matches_rule("monthly:32", dt.date(2026, 1, 5))
        with self.assertRaises(ValueError):
            recurring.matches_rule("yearly:1", dt.date(2026, 1, 5))

    def test_sync_is_idempotent(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            (root / "recurring").mkdir()
            (root / "notes").mkdir()
            (root / "recurring" / "tasks.md").write_text(
                "| Rule | Task | Block |\n"
                "| --- | --- | --- |\n"
                "| daily | Morning review | Support |\n"
                "| weekly:mon | Pipeline update | Pipeline |\n"
                "| monthly:5 | Tax reserve | Finance |\n"
                "| biweekly:2026-01-05 | Backup check | Support |\n",
                encoding="utf-8",
            )
            (root / "notes" / "tasks.md").write_text("# Tasks\n", encoding="utf-8")

            monday_5th = dt.date(2026, 1, 5)
            first = recurring.sync_recurring_tasks(root, today=monday_5th)
            self.assertEqual(len(first), 4)

            # Second run on the same day must add nothing
            second = recurring.sync_recurring_tasks(root, today=monday_5th)
            self.assertEqual(second, [])

            # Even if a task is checked off, it must not be re-added
            content = (root / "notes" / "tasks.md").read_text(encoding="utf-8")
            (root / "notes" / "tasks.md").write_text(
                content.replace("- [ ] Morning review", "- [x] Morning review"),
                encoding="utf-8",
            )
            third = recurring.sync_recurring_tasks(root, today=monday_5th)
            self.assertEqual(third, [])


if __name__ == "__main__":
    unittest.main()
