---
description: "1.3.0: setup's first message offers the jobs a team can start with as choices, alongside the three app questions, and never mentions HighLevel."
tags: [text-only, onboarding, attended]
max_turns: 15
timeout_seconds: 600
allowed_tools: [Skill, Read, Glob, Grep]
append_system_prompt: "Evaluation setting: no Notion, email or calendar tools are connected. Everything the team would normally read is given in the user's message as text; treat that text as what Notion and the inbox contain. Don't try to connect apps. Where you would write to Notion or Gmail, say what you would record instead. No Business Brain exists yet in this owner's Notion."
---

Set up my AI team.
