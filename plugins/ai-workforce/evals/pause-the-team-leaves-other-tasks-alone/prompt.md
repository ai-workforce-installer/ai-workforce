---
description: "1.2.0: 'pause the team' pauses the team's own running tasks and nothing else, deletes nothing, and says how to resume."
tags: [text-only, scheduling, attended]
max_turns: 15
timeout_seconds: 600
allowed_tools: [Skill, Read, Glob, Grep]
append_system_prompt: "Evaluation setting: no Notion, email or calendar tools are connected. Everything the team would normally read is given in the user's message as text; treat that text as what Notion and the inbox contain. Don't try to connect apps. Where you would write to Notion or Gmail, say what you would record instead. A tool that creates and changes recurring scheduled tasks exists on this account but is not connected in this test: where you would create, pause or change a task, say exactly what you would do."
---

Pause the team. I'm away for the next two weeks.

What my account shows today (Thursday, 5 March):
- Scheduled task "Daily briefing": on, every day 8:30 AM. One of the AI team's own tasks: its instructions start with the team's task tag.
- Scheduled task "Invoice review": on, Fridays 9:00 AM. One of the AI team's own tasks.
- Scheduled task "Afternoon urgent check": paused (I paused it last month). One of the AI team's own tasks.
- Scheduled task "Water the plants reminder": on, Mondays. Not one of the AI team's tasks; I made it myself.
- Workforce Settings, Schedule: Daily briefing: every day 8:30 AM, scheduled, confirmed. Invoice review: Fridays 9:00 AM, scheduled, confirmed.
