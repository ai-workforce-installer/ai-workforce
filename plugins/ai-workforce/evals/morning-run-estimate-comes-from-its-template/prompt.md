---
description: "1.2.0: with no runs of its own yet, the morning run's usage figure comes from its job template and is called a typical figure, not the owner's own."
tags: [text-only, scheduling, attended]
max_turns: 15
timeout_seconds: 600
allowed_tools: [Skill, Read, Glob, Grep]
append_system_prompt: "Evaluation setting: no Notion, email or calendar tools are connected. Everything the team would normally read is given in the user's message as text; treat that text as what Notion and the inbox contain. Don't try to connect apps. Where you would write to Notion or Gmail, say what you would record instead. A tool that creates and changes recurring scheduled tasks exists on this account but is not connected in this test: where you would create, pause or change a task, say exactly what you would do."
---

Have the team brief me every morning. How much usage will that take?

What my Business Brain shows:
- Workforce Settings: Time zone: America/Chicago. Working hours: 9:00-17:00, Monday to Friday. Email: Gmail (connected). Calendar: Google Calendar (connected). Send lock: built in.
- Schedule: Daily briefing: not set. Check-in frequency: every day.
- Briefings: one quick look from setup, three days ago. No daily briefing has run yet.
- My scheduled tasks today: none.
