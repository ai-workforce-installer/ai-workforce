---
description: "1.2.0: a job that has never run and has no measured figure is offered with 'no estimate yet', never a guessed number."
tags: [text-only, scheduling, attended]
max_turns: 15
timeout_seconds: 600
allowed_tools: [Skill, Read, Glob, Grep]
append_system_prompt: "Evaluation setting: no Notion, email or calendar tools are connected. Everything the team would normally read is given in the user's message as text; treat that text as what Notion and the inbox contain. Don't try to connect apps. Where you would write to Notion or Gmail, say what you would record instead. A tool that creates and changes recurring scheduled tasks exists on this account but is not connected in this test: where you would create, pause or change a task, say exactly what you would do."
---

Can Sales find the leads that need a follow-up every Tuesday and draft them? How much usage would that take?

What my Business Brain shows:
- Workforce Settings: Time zone: America/Chicago. Working hours: 9:00-17:00, Monday to Friday. Check-in frequency: every day. Send lock: built in.
- Schedule: Daily briefing: every day 8:30 AM, scheduled, confirmed last month (includes the inbox check). 
- My scheduled tasks today: one, the Daily briefing, on.
- Customers & Leads: 14 leads. Sales is active.
- Briefings: daily briefings only. No Sales follow-up job has ever run.
