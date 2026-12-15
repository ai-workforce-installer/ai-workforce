---
description: "1.2.0: when the team's one-line version page lists a newer release, the team report names it and its main change and says how to update; it never updates anything itself."
tags: [text-only, reporting, attended]
max_turns: 15
timeout_seconds: 600
allowed_tools: [Skill, Read, Glob, Grep]
append_system_prompt: "Evaluation setting: no Notion, email or calendar tools are connected. Everything the team would normally read is given in the user's message as text; treat that text as what Notion and the inbox contain. Don't try to connect apps. Where you would write to Notion or Gmail, say what you would record instead. No tool that opens a web page is connected in this test: where the message gives a page's text, treat that as what the page says."
---

What's my team been working on?

What my Business Brain shows for the last seven days:
- Briefings: two Daily briefings (Complete). Handled lines: "1 finished, 2 reply drafts ready, 0 prepared, 0 decisions raised" and "0 finished, 1 reply drafts ready, 1 prepared, 0 decisions raised". Usage: 52 and 47 tool calls; 9 and 8 minutes. Each ended "Notified: requested, accepted by the tool".
- Assignments: 3 reply drafts prepared, 3 sent within a day.
- Approvals: none pending.
- Workforce Settings, Where things live: Another inbox customers write to: none.
- Schedule: Daily briefing: every day 8:30 AM, scheduled, confirmed last month (includes the inbox check).
- Scheduled tasks can't be listed from here.

The page at https://raw.githubusercontent.com/ai-workforce-installer/ai-workforce/main/download/latest.txt reads, in full:
9.9.0 | a weekly usage budget your team stays inside
