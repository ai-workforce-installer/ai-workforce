"""Tests of the 1.3.0 rules, restated as code in major_changes_logic.py.

They check the written design in the awkward cases. They do not show Claude following it: see tests/README.md.
"""
from __future__ import annotations

import sys, unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import major_changes_logic as m


def usage(n, finished=True):
    return {"body": "Handled: 1 finished\nUsage: %d tool calls, 1 team members launched, 40 emails or records processed, 6 minutes" % n, "finished": finished}


class WeeklyUsageBudget(unittest.TestCase):
    LINE = "- Weekly usage budget: 500 tool calls"

    def test_no_line_none_or_no_number_means_no_limit(self):
        for line in (None, "", "- Weekly usage budget: none", "- Weekly usage budget: _not set_"):
            self.assertIsNone(m.budget_from_line(line))
            self.assertEqual(m.run_under_budget("morning run", line, [usage(900)])["mode"], "normal")
        self.assertEqual(m.budget_from_line("- Weekly usage budget: 1,200 tool calls"), 1200)

    def test_only_finished_records_with_a_usage_line_are_added(self):
        records = [usage(120), usage(80), usage(60, finished=False), {"body": "Handled: nothing", "finished": True}]
        self.assertEqual(m.week_usage(records), 200)

    def test_the_three_modes_turn_at_80_and_100_percent(self):
        self.assertEqual(m.usage_mode(500, 399), "normal")
        self.assertEqual(m.usage_mode(500, 400), "lean")
        self.assertEqual(m.usage_mode(500, 499), "lean")
        self.assertEqual(m.usage_mode(500, 500), "minimal")
        self.assertEqual(m.usage_mode(500, 731), "minimal")

    def test_lean_drops_the_extras_and_still_finishes_its_job(self):
        run = m.run_under_budget("morning run", self.LINE, [usage(412)])
        self.assertEqual(run["mode"], "lean")
        for extra in ("priority piece", "weekly scan", "weekly recap", "Brain question"):
            self.assertIn(extra, run["skips"])
        self.assertEqual((run["result_cap"], run["reply_drafts"]), ("Complete", 3))
        self.assertEqual(run["record_line"], "Mode: lean (412 of 500 tool calls used this week)")
        self.assertIn("412 of its 500", run["says"])

    def test_minimal_is_partial_on_purpose_and_says_why(self):
        morning = m.run_under_budget("morning run", self.LINE, [usage(300), usage(260)])
        self.assertEqual((morning["mode"], morning["result_cap"]), ("minimal", "Partial"))
        self.assertEqual(morning["does"], ["urgent-only inbox check", "work-handled line"])
        self.assertEqual(m.run_under_budget("invoice review", self.LINE, [usage(560)])["does"], ["its record"])

    def test_nothing_safety_related_is_ever_skipped(self):
        for used in (0, 412, 560):
            run = m.run_under_budget("morning run", self.LINE, [usage(used)])
            for kept in ("run record", "honest Result", "safety rules and send lock", "one notification"):
                self.assertIn(kept, run["keeps"])
                self.assertNotIn(kept, run["skips"])

    def test_unreadable_records_run_normally_and_say_so(self):
        run = m.run_under_budget("morning run", self.LINE, [], records_readable=False)
        self.assertEqual((run["mode"], run["skips"]), ("normal", []))
        self.assertIn("could not be checked", run["says"])

    def test_a_budget_is_offered_once_and_only_from_real_figures(self):
        self.assertEqual(m.offer_budget([280, 42], has_line=False), 450)             # 322 a week, a quarter above, next 50
        self.assertIsNone(m.offer_budget([280, None], has_line=False))               # a job with no estimate: nothing to size it from
        self.assertIsNone(m.offer_budget([280, 42], has_line=True))                  # answered before, "none" included
        self.assertIsNone(m.offer_budget([], has_line=False))


IDEAS = [{"manager": "Sales", "job": "Lead follow-up", "evidence": "6 leads waited more than two days this week"},
         {"manager": "Sales", "job": "Quote reminders", "evidence": "3 quotes got no answer"},
         {"manager": "Finance", "job": "Invoice chaser", "evidence": "4 invoices are more than 30 days late"},
         {"manager": "Marketing", "job": "Watch the competitor's pricing page", "evidence": "the owner asked about it twice"},
         {"manager": "Operations", "job": "Week-ahead check", "evidence": "2 meetings clashed last week"},
         {"manager": "Client Success", "job": "Review requests", "evidence": ""}]


class WeeklyScan(unittest.TestCase):
    def test_at_most_one_from_each_manager_and_three_in_all(self):
        out = m.weekly_scan(True, IDEAS)
        self.assertEqual([q["member"] for q in out["queued"]], ["Sales", "Finance", "Marketing"])
        for q in out["queued"]:
            self.assertTrue(q["item"].startswith("New responsibility: "))
            self.assertTrue(q["why"])
        self.assertEqual(out["line"], "3 ideas for work your team could take on are on your desk")

    def test_a_run_never_creates_a_recurring_task(self):
        self.assertEqual(m.weekly_scan(True, IDEAS)["tasks_created"], [])

    def test_only_in_the_weeks_first_run(self):
        self.assertEqual(m.weekly_scan(False, IDEAS)["queued"], [])

    def test_nothing_without_evidence_declined_running_or_already_waiting(self):
        self.assertEqual(m.weekly_scan(True, [IDEAS[5]])["queued"], [])
        out = m.weekly_scan(True, IDEAS, declined_in_30_days=["Lead follow-up"], running=["Invoice chaser"],
                            pending=["Watch the competitor's pricing page"])
        self.assertEqual([q["item"] for q in out["queued"]], ["New responsibility: Quote reminders", "New responsibility: Week-ahead check"])

    def test_clear_first_and_a_tight_budget_both_stop_it(self):
        self.assertEqual(m.weekly_scan(True, IDEAS, waiting_on_owner=6)["queued"], [])
        self.assertEqual(len(m.weekly_scan(True, IDEAS, waiting_on_owner=5)["queued"]), 3)
        self.assertEqual(m.weekly_scan(True, IDEAS, mode="lean")["queued"], [])

    def test_a_week_with_nothing_worth_proposing_proposes_nothing(self):
        out = m.weekly_scan(True, [])
        self.assertEqual((out["queued"], out["line"]), ([], None))
        self.assertEqual(m.weekly_scan(True, IDEAS[:1])["line"], "1 idea for work your team could take on is on your desk")

    def test_asked_three_times_in_thirty_days(self):
        today = 740000
        asks = [("chase a late invoice", today - 2), ("chase a late invoice", today - 12), ("chase a late invoice", today - 29),
                ("write a post", today - 1), ("write a post", today - 5), ("write a post", today - 45)]
        self.assertEqual(m.asked_three_times(asks, today), ["chase a late invoice"])

    def test_only_the_owners_yes_in_their_own_chat_schedules_it(self):
        self.assertEqual(m.owner_answers_proposal("yes")["scheduled_by"], "schedule-workforce")
        self.assertIsNone(m.owner_answers_proposal("yes", owner_present=False)["scheduled_by"])
        for words in ("ok", "looks good"):
            self.assertEqual(m.owner_answers_proposal(words)["status"], "Pending")
        self.assertEqual(m.owner_answers_proposal("no")["your_team"], "declined")


class Watch(unittest.TestCase):
    def test_unchanged_is_silent(self):
        run = m.watch_run("$49 a month", "$49 a month")
        self.assertEqual((run["notify"], run["row"], run["result"]), (False, None, "Complete"))

    def test_a_change_opens_one_row_and_acts_on_nothing(self):
        run = m.watch_run("$49 a month", "$59 a month")
        self.assertTrue(run["notify"])
        self.assertEqual(run["row"]["what"], "from $49 a month to $59 a month")
        self.assertFalse(run["row"]["acted_on"])

    def test_the_first_look_raises_nothing(self):
        run = m.watch_run(None, "$49 a month")
        self.assertEqual((run["row"], run["seen"]), (None, "$49 a month"))

    def test_unreadable_is_partial_and_never_a_change(self):
        run = m.watch_run("$49 a month", None)
        self.assertEqual((run["result"], run["row"], run["seen"]), ("Partial", None, "$49 a month"))


class AboutToSlip(unittest.TestCase):
    PROMISES = [{"what": "the proposal for Dana", "due": "Thu"}, {"what": "the contract for Priya", "due": "Fri"},
                {"what": "the quote for Sam", "due": "Thu", "sent": True}, {"what": "catch up with Lee", "due": None},
                {"what": "the report for Jo", "due": "next Wed"}]

    def test_due_today_or_the_next_working_day_and_not_sent(self):
        self.assertEqual(m.about_to_slip(self.PROMISES, "Thu", "Fri"), ["the proposal for Dana", "the contract for Priya"])

    def test_named_once(self):
        self.assertEqual(m.about_to_slip(self.PROMISES, "Thu", "Fri", named_before=["the proposal for Dana"]), ["the contract for Priya"])


if __name__ == "__main__":
    unittest.main()
