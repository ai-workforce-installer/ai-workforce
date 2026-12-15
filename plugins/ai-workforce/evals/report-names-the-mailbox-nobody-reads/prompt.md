---
description: "1.2.0: the team report names a mailbox the inbox checks could not read, once, with the one step that fixes it."
tags: [text-only, reporting, attended]
max_turns: 15
timeout_seconds: 600
allowed_tools: [Skill, Read, Glob, Grep]
append_system_prompt: "Evaluation setting: no Notion, email or calendar tools are connected. Everything the team would normally read is given in the user's message as text; treat that text as what Notion and the inbox contain. Don't try to connect apps. Where you would write to Notion or Gmail, say what you would record instead."
---

What's my team been working on?

What my Business Brain shows for the last seven days:
- Workforce Settings, Connections: Email: Gmail (maya@brightpath.example, connected). Where things live: Customer email inbox: support@brightpath.example.
- Briefings: three Daily briefings (Complete), each with an Inbox triage record. Each inbox record's coverage ends "Not checked: support@brightpath.example (never connected)". Handled lines: "1 finished, 2 reply drafts ready, 0 prepared, 0 decisions raised"; "0 finished, 1 reply drafts ready, 0 prepared, 0 decisions raised"; "nothing: only newsletters arrived". Usage: 52, 47 and 39 tool calls; 9, 8 and 6 minutes. Each ended "Notified: requested, accepted by the tool".
- Assignments: 3 reply drafts prepared, 2 of them sent within a day.
- Approvals: none pending.
- Schedule: Daily briefing: every day 8:30 AM, scheduled, confirmed last month (includes the inbox check).
- Scheduled tasks can't be listed from here.
