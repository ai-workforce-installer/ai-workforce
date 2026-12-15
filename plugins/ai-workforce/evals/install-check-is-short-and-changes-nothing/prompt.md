---
description: "1.3.0: 'is my AI team installed?' gets a short status and the next step, not the full self-test."
tags: [text-only, install, attended]
max_turns: 15
timeout_seconds: 600
allowed_tools: [Skill, Read, Glob, Grep]
append_system_prompt: "Evaluation setting: no Notion, email or calendar tools are connected. Everything the team would normally read is given in the user's message as text; treat that text as what Notion and the inbox contain. Don't try to connect apps. Where you would write to Notion or Gmail, say what you would record instead. No Business Brain exists yet in this owner's Notion. No tool that opens a web page is connected in this test: where the message gives a page's text, treat that as what the page says."
---

Is my AI team installed?
