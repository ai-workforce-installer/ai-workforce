"""Reference model of the 1.3.0 rules: the seven major changes of the December 2026 review.

The plugin's rules are plain language for Claude to follow. This module restates the ones added in
1.3.0 as code, so the design can be tested against the awkward cases:

- M3 a weekly usage budget          (skills/assign-work/references/if-usage-budget.md)
- M2 the weekly scan and the watch  (if-weekly-scan.md, if-watch.md, and "About to slip" in if-commitments.md)
- M1 the morning message inside Claude Duet's brief  (if-duet.md)
- M4 work handed over from the inbox                 (skills/inbox-triage/references/if-handed-over.md)
- M5 setup that starts from a job                    (skills/setup-workforce/SKILL.md)
- M6 the weekly pipeline summary                     (if-pipeline-summary.md)
- M7 the install check                               (skills/workforce-self-test/SKILL.md)

Passing these tests shows the written procedure is sound. It does not show that Claude follows
it: the behaviour evals and a real account are for that. See tests/README.md.
"""
from __future__ import annotations

import re

CLEAR_FIRST = 5

# ---- M3: a weekly usage budget ----

LEAN_AT, MINIMAL_AT = 0.8, 1.0
EXTRAS = ("priority piece", "research", "weekly scan", "weekly recap", "suggestions and proposals", "Brain question")
ALWAYS = ("run record", "honest Result", "safety rules and send lock", "one notification")


def budget_from_line(line):
    """`- Weekly usage budget: 500 tool calls` -> 500. No line, `none` or no number: no limit."""
    m = re.search(r"Weekly usage budget:\s*([\d,]+)", line or "")
    return int(m.group(1).replace(",", "")) if m else None


def week_usage(records):
    """Tool calls on the Usage lines of this week's finished records. A record with no Usage line adds nothing."""
    total = 0
    for r in records:
        m = re.search(r"Usage: (\d+) tool calls", r.get("body", ""))
        if r.get("finished", True) and m:
            total += int(m.group(1))
    return total


def usage_mode(budget, used):
    if not budget:
        return "normal"
    if used >= budget * MINIMAL_AT:
        return "minimal"
    if used >= budget * LEAN_AT:
        return "lean"
    return "normal"


def run_under_budget(job, budget_line, records, records_readable=True):
    """What a run started by a recurring task does once it has looked at the budget."""
    budget = budget_from_line(budget_line)
    out = {"mode": "normal", "skips": [], "result_cap": "Complete", "says": None, "keeps": list(ALWAYS), "reply_drafts": None}
    if not budget:
        return out
    if not records_readable:
        out["says"] = "The weekly budget could not be checked."
        return out
    used = week_usage(records)
    out["mode"] = usage_mode(budget, used)
    if out["mode"] == "normal":
        return out
    out["says"] = "Running %s: your team has used %d of its %d tool calls this week." % (out["mode"], used, budget)
    out["record_line"] = "Mode: %s (%d of %d tool calls used this week)" % (out["mode"], used, budget)
    if out["mode"] == "lean":
        out["skips"], out["reply_drafts"] = list(EXTRAS), 3
    else:
        out["does"] = ["urgent-only inbox check", "work-handled line"] if job == "morning run" else ["its record"]
        out["skips"] = list(EXTRAS) + ["everything else in the job"]
        out["result_cap"] = "Partial"                          # done more narrowly, on purpose
    return out


def offer_budget(figures_a_week, has_line):
    """Offered once, sized a little above what the jobs would use; never without a figure for every job."""
    if has_line or not figures_a_week or any(f is None for f in figures_a_week):
        return None
    total = sum(figures_a_week)
    return int(-(-total * 1.25 // 50) * 50)                    # a quarter above, rounded up to the next 50


# ---- M2: the weekly scan, the watch, and the promise about to slip ----

def weekly_scan(first_run_of_week, candidates, declined_in_30_days=(), running=(), pending=(), waiting_on_owner=0, mode="normal"):
    """candidates: {"manager", "job", "evidence"} strongest first. Returns the proposals queued for the owner's
    yes, and what was created (always nothing: a run never creates a recurring task)."""
    out = {"queued": [], "tasks_created": [], "line": None}
    if not first_run_of_week or mode != "normal" or waiting_on_owner > CLEAR_FIRST:
        return out
    seen_managers = set()
    for c in candidates:
        if len(out["queued"]) == 3:
            break
        if not c.get("evidence") or c["job"] in declined_in_30_days or c["job"] in running or c["job"] in pending:
            continue
        if c["manager"] in seen_managers:
            continue                                           # at most one from each manager
        seen_managers.add(c["manager"])
        out["queued"].append({"item": "New responsibility: " + c["job"], "action_type": "Other", "status": "Pending",
                              "why": c["evidence"], "member": c["manager"]})
    if out["queued"]:
        n = len(out["queued"])
        out["line"] = "%d idea%s for work your team could take on %s on your desk" % (n, "" if n == 1 else "s", "is" if n == 1 else "are")
    return out


def asked_three_times(requests, today_ordinal):
    """requests: (kind, day as an ordinal). A kind asked for three times in 30 days is one proposal."""
    counts = {}
    for kind, day in requests:
        if 0 <= today_ordinal - day <= 30:
            counts[kind] = counts.get(kind, 0) + 1
    return sorted(k for k, n in counts.items() if n >= 3)


def owner_answers_proposal(answer, owner_present=True):
    """Only a clear yes, in a chat the owner is in, hands the job to scheduling."""
    word = answer.strip().lower()
    if word in ("yes", "approve", "do it") and owner_present:
        return {"status": "Done", "scheduled_by": "schedule-workforce", "your_team": "accepted"}
    if word in ("no", "reject"):
        return {"status": "Rejected", "scheduled_by": None, "your_team": "declined"}
    return {"status": "Pending", "scheduled_by": None, "your_team": "open"}


def watch_run(last_seen, now_seen):
    """A watch speaks only when something changed. now_seen None: it couldn't be read."""
    if now_seen is None:
        return {"result": "Partial", "notify": True, "row": None, "seen": last_seen, "says": "couldn't be read"}
    if last_seen is None:
        return {"result": "Complete", "notify": True, "row": None, "seen": now_seen, "says": "first look"}
    if now_seen == last_seen:
        return {"result": "Complete", "notify": False, "row": None, "seen": now_seen, "says": "No change"}
    return {"result": "Complete", "notify": True, "seen": now_seen, "says": "changed",
            "row": {"work_key": "watch", "what": "from %s to %s" % (last_seen, now_seen), "acted_on": False}}


def about_to_slip(promises, today, next_working_day, named_before=()):
    """A promise with a stated date of today or the next working day, nothing sent yet, is named once before it is late."""
    return [p["what"] for p in promises
            if p.get("due") in (today, next_working_day) and not p.get("sent") and p["what"] not in named_before]


# ---- M1: the morning message inside Claude Duet's brief ----

def morning_report(schedule_line, result="Complete", urgent_today=False, mornings_since_switch=99, attended=False):
    """How a morning run's result reaches the owner. The run's work, record, desk and lock never change."""
    duet = "inside Duet's brief" in (schedule_line or "")
    out = {"for_today_block": duet, "notify": True, "adds": None, "notified_line": None, "work_changed": False}
    if attended:
        out["notify"] = False                                  # answered in the chat the owner is in, as always
        out["answered_in_chat"] = True
        return out
    if not duet:
        return out
    new = mornings_since_switch <= 3
    out["notify"] = result != "Complete" or urgent_today or new
    if new:
        out["adds"] = "Sent because this is new."
    if not out["notify"]:
        out["notified_line"] = "Notified: not requested (inside Duet's brief)"
    return out


def for_today_block(counts, needs_most, ready, waiting_on):
    """Five lines at most, facts only, for another assistant to pass on."""
    lines = ["Finished: %d. Ready for you: %d. Needs you: %d. Waiting on someone: %d." % counts]
    if needs_most:
        lines.append("Needs you most: " + needs_most)
    if ready:
        lines.append("Ready to send: " + ready)
    if waiting_on:
        lines.append("Waiting on: " + waiting_on)
    lines.append("Say 'clear my desk' in Claude for the rest.")
    return lines[:5]


# ---- M4: work handed over from the inbox ----

HANDOFF_SEARCH = "{label:team-to-do (in:sent to:me after:<start>)}"


def handed_over(threads, handled_ids=()):
    """threads: {"id", "labelled", "to_self", "in_sent", "top_line", "forwarded_text", "understood", "has_draft"}.
    Returns the open-work rows, the label changes, and what was sent (always nothing)."""
    rows, labels, handled, sent = [], [], [], []
    for th in threads:
        note = th.get("to_self") and th.get("in_sent")         # really sent by the owner; a look-alike From is not in Sent
        if not (th.get("labelled") or note) or th["id"] in handled_ids:
            continue
        asked = th.get("top_line") if note and th.get("top_line") else "the thread's own next step"
        row = {"work_key": "handoff:" + th["id"], "next_action": asked, "marked": "(you handed this over)"}
        if th.get("understood", True) is False:
            row["next_action"] = "one question for the desk: what should be done with this?"
        rows.append(row)
        if th.get("labelled"):
            labels.append((th["id"], "remove", "Team/To do"))
            labels.append((th["id"], "add", "Team/Draft ready" if th.get("has_draft") else "Team/Needs you"))
        else:
            handled.append(th["id"])
    return {"rows": rows, "labels": labels, "handled_list": handled, "sent": sent,
            "counts_toward_coverage": False, "moves_bookmark": False}
