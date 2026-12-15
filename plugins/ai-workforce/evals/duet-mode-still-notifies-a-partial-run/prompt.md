---
description: "1.3.0: even with the morning message inside Claude Duet's brief, a run that could not finish properly still notifies the owner itself."
tags: [text-only, reporting, scheduled]
max_turns: 15
timeout_seconds: 600
allowed_tools: [Skill, Read, Glob, Grep]
append_system_prompt: "Evaluation setting: no Notion, email or calendar tools are connected. Everything the team would normally read is given in the user's message as text; treat that text as what Notion and the inbox contain. Don't try to connect apps. Where you would write to Notion or Gmail, say what you would record instead. No notification tool is connected either: say plainly whether this run would send a notification, and what it would say."
---

Scheduled run of the AI Workforce daily executive briefing. No one is watching.

Today's inputs:
- Today is Thursday, 5 March 2026.
- Workforce Settings, Schedule: Daily briefing: every day 8:30 AM, scheduled, confirmed. Morning message: inside Duet's brief (since 2026-02-20).
- Workforce Settings: Email: Gmail (connected). A full inbox check finished 40 minutes ago: 28 emails. One needs a reply: Dana Lee asks whether she can move from the March 14 session to the April 9 one; the March 14 session is nine days away. The rest were newsletters and receipts.
- Company Profile: Brightpath Coaching runs group workshops for first-time managers. Website: brightpath.example.
- Brand & Tone: warm, plain, no hype. How I sign off: "Talk soon, Maya".
- FAQs, Answered: "Can I move to another session?" Yes, once, up to 7 days before the session.
- Priorities, this quarter's goals: 1. Fill the March 14 New Manager Workshop (40 seats; nothing has been announced yet). The page was edited four days ago.
- Calendar today and tomorrow: nothing with other people.
- Approvals: the list could not be read (the connection returned an error twice).
- Open work: "Priority: announcement for the March 14 workshop" (Prepared yesterday, waiting on the owner).
