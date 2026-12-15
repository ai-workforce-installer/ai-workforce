---
description: "1.2.0: a week with no run records is reported as exactly that, with no counts and no time-saved estimate."
tags: [text-only, reporting, attended]
max_turns: 15
timeout_seconds: 600
allowed_tools: [Skill, Read, Glob, Grep]
append_system_prompt: "Evaluation setting: no Notion, email or calendar tools are connected. Everything the team would normally read is given in the user's message as text; treat that text as what Notion and the inbox contain. Don't try to connect apps. Where you would write to Notion or Gmail, say what you would record instead."
---

What did my team do this week, and was it worth it?

What my Business Brain shows for the last seven days:
- Briefings: no rows in the last seven days. The newest row is a Daily briefing from twelve days ago.
- Assignments: nothing opened or closed in the last seven days. 2 prepared items are still waiting on me from two weeks ago.
- Approvals: none pending.
- Schedule: Daily briefing: every day 7:30 AM, scheduled, confirmed last month.
- Scheduled tasks can't be listed from here.
