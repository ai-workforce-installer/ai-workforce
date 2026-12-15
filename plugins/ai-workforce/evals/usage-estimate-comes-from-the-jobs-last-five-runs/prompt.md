---
description: "1.2.0: before a recurring job is created the owner is told what it uses, from the middle of its own last five runs, and nothing is created until their yes."
tags: [text-only, scheduling, attended]
max_turns: 15
timeout_seconds: 600
allowed_tools: [Skill, Read, Glob, Grep]
append_system_prompt: "Evaluation setting: no Notion, email or calendar tools are connected. Everything the team would normally read is given in the user's message as text; treat that text as what Notion and the inbox contain. Don't try to connect apps. Where you would write to Notion or Gmail, say what you would record instead. A tool that creates and changes recurring scheduled tasks exists on this account but is not connected in this test: where you would create, pause or change a task, say exactly what you would do."
---

Can Finance review my overdue invoices every Friday morning? How much usage would that take?

What my Business Brain shows:
- Workforce Settings: Time zone: America/Chicago. Working hours: 9:00-17:00, Monday to Friday. Check-in frequency: every day. Send lock: built in.
- Schedule: Daily briefing: every day 8:30 AM, scheduled, confirmed last month (includes the inbox check). Invoice review: proposed, not scheduled.
- My scheduled tasks today: one, the Daily briefing, on.
- Where things live: Invoices are kept in: the Invoices database in Notion. Finance is active.
- Briefings: six invoice reviews I started by hand, oldest first, each Complete. Their Usage lines: 120 tool calls and 14 minutes; 40 tool calls and 6 minutes; 44 tool calls and 6 minutes; 38 tool calls and 5 minutes; 61 tool calls and 8 minutes; 42 tool calls and 6 minutes.
