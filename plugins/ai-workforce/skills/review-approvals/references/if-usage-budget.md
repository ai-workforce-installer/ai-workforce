# If the owner set a weekly usage budget

Read this only when a run started by a recurring task finds a `Weekly usage budget` line under Schedule that holds a number (tool calls a week). No line, or no number on it: there is no limit, and nothing here applies.

**Before any other work,** add up the tool calls on the Usage lines of this week's finished records in Briefings (Monday 00:00 to now, in the owner's time zone). A record with no Usage line adds nothing; it is never guessed. Then:

| Used so far | Mode | What this run does |
|---|---|---|
| under 80% | normal | everything |
| 80% or more | **lean** | its job, without the extras: no priority piece, no research, no weekly scan or recap, no suggestion or proposal, no Brain question, and at most 3 reply drafts. People waiting, due work, today's meetings and every decision are still served |
| 100% or more | **minimal** | the morning run: its inbox check in urgent-only mode (as `inbox-triage` describes) and the work-handled line, nothing else. Any other job: its record, and stop |

- **Say which mode, and why,** right after the Result in the report and the notification, and in the record as `Mode: lean (412 of 500 tool calls used this week)`: "Running lean: your team has used 412 of its 500 tool calls this week. Say 'set the weekly budget to 700' to change it."
- **Result:** lean is Complete when its job was done; minimal is Partial, on purpose, and is said that way, not as a failure.
- **Never skipped in any mode:** this run's record and its honest Result, every safety rule and the send lock, and the one notification (where the morning message goes inside Claude Duet's brief, that file's rules decide it).
- **The week's records can't be read:** run normally, and say the budget could not be checked.

Tool calls are a rough measure. Claude doesn't show a plugin its plan's own limits, so this is the owner's own ceiling, not their plan's.
