"""Reference model of the 1.2.0 rules: the team finds its own work and shows what it used.

The plugin's rules are plain language for Claude to follow. This module restates the ones added
in 1.2.0 as code, so the design can be tested against the awkward cases:

- stale goals and the empty morning      (skills/assign-work/references/if-goals-stale.md)
- the week's recap                       (skills/assign-work/references/if-weekly-recap.md)
- a usage figure before a job is created (skills/schedule-workforce/SKILL.md, step 4)
- "pause the team" and "resume the team" (skills/schedule-workforce/SKILL.md, "Changing or pausing")
- the one Brain question                 (skills/daily-executive-briefing/SKILL.md, Worth knowing)
- mail nobody reads, and a newer version (skills/team-report/SKILL.md)

Passing these tests shows the written procedure is sound. It does not show that Claude follows
it: the behaviour evals and a real account are for that. See tests/README.md.
"""
from __future__ import annotations

import re

# ---- Q1: stale goals, and never an empty morning ----

STALE_WORDS = ("paused", "on hold", "postponed", "cancelled", "done")
STALE_AFTER_DAYS = 30
CLEAR_FIRST = 5           # more than this many things waiting on the owner: no new optional work


def goal_is_stale(line, ruled_out=()):
    """A goal's own line says so, or the owner's corrections cover it."""
    text = line.lower()
    return any(word in text for word in STALE_WORDS) or any(r.lower() in text for r in ruled_out)


def all_goals_stale(goals, days_since_priorities_changed=None, ruled_out=()):
    """No goals at all counts. An unknown age is never taken as stale. One live goal is enough."""
    if not goals:
        return True
    if days_since_priorities_changed is not None and days_since_priorities_changed >= STALE_AFTER_DAYS:
        return True
    return all(goal_is_stale(g, ruled_out) for g in goals)


def piece_allowed(goal, ruled_out=()):
    """The morning's priority piece: never toward a goal that is off. A goal that is only old (nobody has
    edited Priorities for a month) keeps getting its piece until the owner says otherwise."""
    return not goal_is_stale(goal, ruled_out)


def interim_goals(goals, evidence, days_since_priorities_changed=None, ruled_out=(), pending=(), rejected=(),
                  waiting_on_owner=0, said_before=False):
    """What a run does about goals. evidence: (goal, the thing the run read that suggests it), strongest first.
    Returns what is said, what is queued for the owner's yes, the report's question, and what was written to
    Priorities (always nothing: a run never writes there)."""
    out = {"notice": None, "queued": [], "question": None, "written_to_priorities": []}
    if not all_goals_stale(goals, days_since_priorities_changed, ruled_out):
        return out
    if not said_before:
        only_old = bool(goals) and not all(goal_is_stale(g, ruled_out) for g in goals)
        out["notice"] = ("You haven't set any goals yet." if not goals
                         else "Your goals haven't changed in %d days. Still the right ones?" % days_since_priorities_changed if only_old
                         else "Your priorities are on hold, so your team has nothing to aim at.")
    if pending or waiting_on_owner > CLEAR_FIRST:
        return out                                            # one already waits, or clear first
    fresh = [(goal, source) for goal, source in evidence if source and goal not in rejected]
    if not fresh:
        out["question"] = "What are the 1-3 things that matter most this quarter?"
        return out
    out["queued"] = [{"item": "Priority suggestion: " + goal, "action_type": "Other", "status": "Pending",
                      "exact_action": "Add '%s' to This quarter's goals on Priorities" % goal, "why": source}
                     for goal, source in fresh[:3]]
    return out


def owner_answers_suggestion(priorities, suggestion, answer, wording=None):
    """Only the owner's yes at the desk adds a goal. Returns (the goals afterwards, the row's status)."""
    if answer.strip().lower() in ("yes", "approve", "add it"):
        goal = wording or suggestion["item"].split(": ", 1)[1]
        kept = [g for g in priorities if g != "not set"]
        return kept + [goal], "Done"
    if answer.strip().lower() in ("no", "reject"):
        return list(priorities), "Rejected"
    return list(priorities), "Pending"                       # "ok", "looks good": an acknowledgement adds nothing


def empty_morning_item(finished, made_ready, rows_past_check_without_draft=(), unanswered=(), faq_waiting=(), owner_already_said=None):
    """Nothing finished and nothing made ready: exactly one item, the first of the three that exists.
    Each list is oldest first. owner_already_said: {a waiting question: what the owner's website or sent mail
    says about it}. Returns what is prepared (or the one question to ask), or None; never more than one."""
    if finished or made_ready:
        return None                                           # the morning wasn't empty
    for kind, waiting in (("next action drafted", rows_past_check_without_draft), ("follow-up drafted", unanswered)):
        if waiting:
            return {"kind": kind, "for": waiting[0], "status": "Prepared"}
    if faq_waiting:
        said = (owner_already_said or {}).get(faq_waiting[0])
        if said:                                              # a proposal for the owner to confirm, never saved as answered
            return {"kind": "answer proposed for the owner to confirm", "for": faq_waiting[0], "status": "Prepared", "from": said}
        return {"kind": "the report's one question", "for": faq_waiting[0], "status": None}     # never a guess
    return None                                               # nothing was waiting: the honest line stands


# ---- Q2: the week's recap ----

MINUTES_EACH = {"reply or follow-up drafted": (3, 5), "needed the owner": (1, 2), "meeting prep": (10, 20),
                "prepared piece": (15, 30), "decision raised": (2, 5)}
KEPT_APART = ("finished", "replies drafted", "sent on yes", "follow-ups caught", "still waiting")


def weekly_recap(records):
    """records: this week's run records, each {"job", "handled": {...}, "counted": {...}, "tool_calls", "readable"}.
    `handled` holds the counts kept apart; `counted` the items the minutes table covers. Nothing is estimated
    but the time, and that is a labelled range."""
    readable = [r for r in records if r.get("readable", True)]
    if not readable:
        return {"says": "No run left a record this week." if not records else "This week's records could not be verified.",
                "numbers": False}
    handled = {k: sum(r.get("handled", {}).get(k, 0) for r in readable) for k in KEPT_APART}
    low = sum(n * MINUTES_EACH[k][0] for r in readable for k, n in r.get("counted", {}).items())
    high = sum(n * MINUTES_EACH[k][1] for r in readable for k, n in r.get("counted", {}).items())
    by_job = {}
    for r in readable:
        if r.get("tool_calls") is not None:                  # a record with no Usage line adds nothing: never guessed
            by_job[r["job"]] = by_job.get(r["job"], 0) + r["tool_calls"]
    total = sum(by_job.values())
    busiest = max(by_job, key=by_job.get) if by_job else None
    return {"numbers": True, "handled": handled, "partial": len(readable) < len(records),
            "time_saved": None if high == 0 else "An estimate: %s to %s hours." % (_hours(low), _hours(high)),
            "used": None if not by_job else "%d tool calls; %s: %d of %d" % (total, busiest, by_job[busiest], total)}


def _hours(minutes):
    return ("%.1f" % (minutes / 60.0)).rstrip("0").rstrip(".")


# ---- Q3: what a job will use, said before the yes ----

def usage_estimate(usage_lines=(), template_range=None, runs_a_week=7):
    """(the line the owner is shown, where it came from). The middle value of the last five runs; else the
    job template's figure; else no estimate. Tool calls only, never a cost."""
    calls = [int(m.group(1)) for m in (re.search(r"Usage: (\d+) tool calls", line) for line in usage_lines) if m][-5:]
    if calls:
        middle = sorted(calls)[len(calls) // 2]
        return ("about %d tool calls a run, about %d a week" % (middle, middle * runs_a_week),
                "from its last %d run%s" % (len(calls), "" if len(calls) == 1 else "s"))
    if template_range:
        low, high = template_range
        return ("about %d to %d tool calls a run, about %d to %d a week" % (low, high, low * runs_a_week, high * runs_a_week),
                "a typical figure, not yours yet")
    return ("no estimate yet; its first runs will show it", "none")


# ---- Q7: pause and resume the whole team ----

TAG = "[AI Workforce task:"


def pause_team(tasks, today, owner_present=True, started_by_task=False):
    """Disable every task of the team's that is on. Returns (the tasks afterwards, the Schedule line or None)."""
    if not owner_present or started_by_task:
        return [dict(t) for t in tasks], None                 # never in a run nobody is watching
    after, turned_off = [], []
    for t in tasks:
        t = dict(t)
        if t["prompt"].startswith(TAG) and t["enabled"]:
            t["enabled"] = False
            turned_off.append(t["name"])
        after.append(t)
    return after, "- Team paused %s: %s" % (today, ", ".join(turned_off) if turned_off else "nothing was on")


def resume_team(tasks, schedule_line, today, owner_present=True, started_by_task=False):
    """Enable only what that pause turned off. Returns (the tasks afterwards, the new Schedule line or None)."""
    if not owner_present or started_by_task or not (schedule_line or "").startswith("- Team paused "):
        return [dict(t) for t in tasks], None                 # nothing the team paused: nothing is turned on
    names = [n.strip() for n in schedule_line.split(": ", 1)[1].split(",")]
    after = []
    for t in tasks:
        t = dict(t)
        if t["name"] in names and t["prompt"].startswith(TAG):
            t["enabled"] = True
        after.append(t)
    return after, "- Team resumed %s" % today


# ---- Q5: one Brain question a day ----

def brain_question(other_question, waiting_on_owner, gaps, asked_in_last_7_days=()):
    """At most one question a day, and this one only when the day has no other. gaps: oldest first."""
    if other_question or waiting_on_owner >= CLEAR_FIRST:
        return None
    for gap in gaps:
        if gap not in asked_in_last_7_days:
            return gap
    return None


# ---- Q6: mail nobody reads ----

def unread_mailboxes(not_checked_lists, where_things_live=None):
    """Each mailbox named once: from the inbox records' Not checked lines, or the owner's own line."""
    named = []
    for listed in not_checked_lists:
        for box in listed:
            if box != "nothing" and box not in named:
                named.append(box)
    if where_things_live and where_things_live.endswith("(not connected)"):
        box = where_things_live.rsplit(" (not connected)", 1)[0].split(": ", 1)[-1]
        if box not in named:
            named.append(box)
    return named


def ask_about_another_inbox(where_things_live, email_connected):
    """Asked only while there is no line; any saved answer, "none" included, ends it."""
    return email_connected and where_things_live is None


# ---- Q8: a newer version, named in one line ----

def newer_version(installed, page):
    """page: the text of the one-line file, or None when it couldn't be read. Only a version number and the
    words after it are used; anything else on the page is ignored. Returns the line to say, or None."""
    if not page:
        return None
    m = re.match(r"\s*(\d+(?:\.\d+){1,3})\s*\|\s*([^\n]{1,200})", page)
    if not m:
        return None
    listed, change = m.group(1), m.group(2).strip()
    if tuple(int(n) for n in listed.split(".")) <= tuple(int(n) for n in installed.split(".")):
        return None
    return "AI Workforce %s is out: %s." % (listed, change.rstrip("."))
